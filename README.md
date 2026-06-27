# MenuDisplay

A personal work in progress project for displaying local restaurant menus for current week near my workplace.

## Status

### Implemented

- [x] Menu parsing system for extracting menu items from a website
- [x] ESP32 is able to retrieve the menu over the internet
- [x] menu.json served over nginx docker container

### Planned

- [ ] E-Display for showing menu
- [ ] Buttons for scrolling different menus
- [ ] Internet access with SIM-card if not using wifi
- [ ] Powered through USB or internal battery
- [ ] Long battery life with deep-sleep and retrieving information only when necessary

## Credentials for python

Add this to your .env file if you want to change your menu.json placement directory

```bash
JSON_OUTPUT_FILE_DIRECTORY="/"
```

## Credentials for arduino

Create a CREDENTIALS.h file into the arduino project

```cpp
#define SSID "MyWifiSSID"
#define PASSWORD "MyVerySecurePassword"
#define JSON_URL "MyUrlForTheJSONFile"
```

## Requirements for arduino

Install the ArduinoJson library

## Requirements for python

Install the requirements.txt to venv

## Docker compose file for serving json

```yaml
services:
  web:
    image: nginx:alpine
    container_name: menu-json
    ports:
      - "9292:80"
    volumes:
      - ./data:/usr/share/nginx/html:ro
      - ./nginx.conf:/etc/nginx/conf.d/default.conf:ro
    restart: unless-stopped

```

## nginx settings

nginx.conf

```bash
server {
    listen 80;
    server_name _;

    root /usr/share/nginx/html;

    location = / {
        default_type application/json;
        try_files /menu.json =404;
    }

    location = /menu.json {
        default_type application/json;
    }
}
```

## Example menu.json

```json
[
  {
    "restaurant": "Mairela",
    "url": "https://www.mairella.fi/3-Lounaslista",
    "menu": [
      {
        "date": "2026-06-29",
        "day": "Maanantai 29.6.",
        "menu": [
          "Nakkikeitto (g,l)",
          "Salaattipöytä",
          "Savulohi, kylmäkastike (g,l)",
          "Kebabkastike (g,l)",
          "Varhaisperuna, kasvikset (g,l)",
          "Mustikkarahka (g,l)",
          "Keittiöstä kasvispihvit (g,l)",
          "Kahvi, tee"
        ]
      },
      {
        "date": "2026-06-30",
        "day": "Tiistai 30.6.",
        "menu": [
          "Chili-porkkanasosekeitto (g,l)",
          "Salaattipöytä",
          "Lihapullat, pippuri-kermakastike (g,l)",
          "Butter chicken(g,l)(fi), naan-leipä (l)",
          "Muusi, riisi, kasvikset (g,l)",
          "Appelsiinikiisseli, salmiakkivaahto (g,l)",
          "Keittiöstä kasvispyörykät (g,l)",
          "Kahvi, tee"
        ]
      },
      {
        "date": "2026-07-01",
        "day": "Keskiviikko 1.7.",
        "menu": [
          "Tomaattikeitto (g,l)",
          "Salaattipöytä",
          "Paistettu muikut, kermaviilikastike (g,l)",
          "Riistakäristys, puolukkahillo (g,l)",
          "Muusi, kasvikset (g,l)",
          "Raparperipaistos, vaniljakastike (g,l)",
          "Keittiöstä paistettu tofu (g,l)",
          "Kahvi, tee"
        ]
      },
      {
        "date": "2026-07-02",
        "day": "Torstai 2.7.",
        "menu": [
          "Parsakaalisosekeitto (g,l)",
          "Salaattipöytä",
          "Kievin kana (g,l)",
          "Härkäruukku (g,l)(fi)",
          "Muusi, riisi,kasvikset (g,l)",
          "Marjapiirakka, vaniljavaahto (g,l)",
          "Keittiöstä soijakasvisruukku (l)",
          "Kahvi, tee"
        ]
      },
      {
        "date": "2026-07-03",
        "day": "Perjantai 3.7.",
        "menu": [
          "Kermainen lohikeitto (g,l)",
          "Salaattipöytä",
          "BBQ- possua (g,l)(fi)",
          "Kaalilaatikko, pulmupuolukka (g,l)(fi)",
          "Hyrskyperunat,kasvikset (g,l)",
          "Jäätelö, hillo (g,l)",
          "Keittiöstä kasviskaalilaatikko (g,l)",
          "Kahvi, tee"
        ]
      }
    ]
  }
]
```
