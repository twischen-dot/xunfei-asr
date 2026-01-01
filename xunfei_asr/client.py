import websocket
import datetime
import hashlib
import base64
import hmac
import json
from urllib.parse import urlencode
import time
import ssl
from wsgiref.handlers import format_date_time
from datetime import datetime
from time import mktime
import _thread as thread
from .config import Config

class XunfeiASR:
    def __init__(self, app_id=None, api_key=None, api_secret=None, config_file=None):
        if app_id and api_key and api_secret:
            self.app_id = app_id
            self.api_key = api_key
            self.api_secret = api_secret
        else:
            config = Config(config_file)
            config.validate()
            self.app_id = config.app_id
            self.api_key = config.api_key
            self.api_secret = config.api_secret

        self.result_text = ""
        self.ws = None

    @classmethod
    def from_env(cls):
        return cls()

    @classmethod
    def from_config(cls, config_file="config.yaml"):
        return cls(config_file=config_file)

    def _create_url(self):
        url = 'wss://ws-api.xfyun.cn/v2/iat'
        now = datetime.now()
        date = format_date_time(mktime(now.timetuple()))

        signature_origin = "host: ws-api.xfyun.cn\n"
        signature_origin += "date: " + date + "\n"
        signature_origin += "GET /v2/iat HTTP/1.1"

        signature_sha = hmac.new(
            self.api_secret.encode('utf-8'),
            signature_origin.encode('utf-8'),
            digestmod=hashlib.sha256
        ).digest()
        signature_sha = base64.b64encode(signature_sha).decode(encoding='utf-8')

        authorization_origin = f'api_key="{self.api_key}", algorithm="hmac-sha256", headers="host date request-line", signature="{signature_sha}"'
        authorization = base64.b64encode(authorization_origin.encode('utf-8')).decode(encoding='utf-8')

        v = {
            "authorization": authorization,
            "date": date,
            "host": "ws-api.xfyun.cn"
        }
        return url + '?' + urlencode(v)

    def _on_message(self, ws, message):
        data = json.loads(message)
        code = data['code']
        if code != 0:
            print(f'Error: {code}, {data}')
            ws.close()
        else:
            result = data["data"]["result"]["ws"]
            for i in result:
                for w in i["cw"]:
                    self.result_text += w["w"]

    def _on_error(self, ws, error):
        print(f"Error: {error}")

    def _on_close(self, ws, a, b):
        pass

    def _on_open(self, ws):
        def run(*args):
            frameSize = 8000
            intervel = 0.04
            status = 0

            with open(self.audio_file, "rb") as fp:
                while True:
                    buf = fp.read(frameSize)
                    if not buf:
                        status = 2

                    if status == 0:
                        d = {
                            "common": {"app_id": self.app_id},
                            "business": {"domain": "iat", "language": "zh_cn", "accent": "mandarin", "vinfo": 1, "vad_eos": 10000},
                            "data": {"status": 0, "format": "audio/L16;rate=16000", "audio": str(base64.b64encode(buf), 'utf-8'), "encoding": "raw"}
                        }
                        ws.send(json.dumps(d))
                        status = 1
                    elif status == 1:
                        d = {"data": {"status": 1, "format": "audio/L16;rate=16000", "audio": str(base64.b64encode(buf), 'utf-8'), "encoding": "raw"}}
                        ws.send(json.dumps(d))
                    else:
                        d = {"data": {"status": 2, "format": "audio/L16;rate=16000", "audio": str(base64.b64encode(buf), 'utf-8'), "encoding": "raw"}}
                        ws.send(json.dumps(d))
                        time.sleep(1)
                        break
                    time.sleep(intervel)
            ws.close()

        thread.start_new_thread(run, ())

    def recognize_file(self, audio_file):
        self.audio_file = audio_file
        self.result_text = ""

        wsUrl = self._create_url()
        websocket.enableTrace(False)
        ws = websocket.WebSocketApp(
            wsUrl,
            on_message=self._on_message,
            on_error=self._on_error,
            on_close=self._on_close
        )
        ws.on_open = self._on_open
        ws.run_forever(sslopt={"cert_reqs": ssl.CERT_NONE})

        return self.result_text
