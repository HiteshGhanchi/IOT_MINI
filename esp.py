    import network, socket, time, _thread
    from machine import Pin, ADC
    import dht
    import json

    # ------------------------------------
    # HARDWARE SETUP
    # ------------------------------------
    LDR_PIN = 34
    DHT_PIN = 4
    RELAY_PIN = 5
    PIR_PIN = 13
    BUZZER_PIN = 12

    ldr = ADC(Pin(LDR_PIN))
    ldr.atten(ADC.ATTN_11DB)

    dht22 = dht.DHT11(Pin(DHT_PIN))
    relay = Pin(RELAY_PIN, Pin.OUT)
    pir = Pin(PIR_PIN, Pin.IN)
    buzzer = Pin(BUZZER_PIN, Pin.OUT)

    relay.value(0)
    buzzer.value(1)

    mode = "NORMAL"
    pir_baseline = pir.value()
    pir_ready_time = time.time() + 5

    state = {
        "ldr": 0,
        "temp": 0,
        "hum": 0,
        "motion": 0,
        "relay": 0,
        "mode": "NORMAL",
        "alert": ""
    }

    # ------------------------------------
    # WIFI SETUP
    # ------------------------------------
    SSID = "ESP32-IOT"
    PASSWORD = "1234    5678"

    ap = network.WLAN(network.AP_IF)
    ap.active(True)
    ap.config(essid=SSID, password=PASSWORD)
    print("AP IP:", ap.ifconfig()[0])


    # ------------------------------------
    # SENSOR THREAD
    # ------------------------------------
    def sensor_loop():
        global mode, pir_baseline

        while True:
            try:
                # LDR
                state["ldr"] = ldr.read()

                # DHT
                dht22.measure()
                state["temp"] = dht22.temperature()
                state["hum"] = dht22.humidity()
                print(state)
            except:
                pass

            # PIR logic
            motion = pir.value()

            if time.time() >= pir_ready_time:
                if mode == "ALERT" and motion != pir_baseline:
                    buzzer.value(0)
                    state["alert"] = "Motion Detected!"
                else:
                    buzzer.value(1)
                    state["alert"] = ""

            state["motion"] = motion

            # Auto light
            if mode == "NORMAL":
                if state["ldr"] < 40:
                    relay.value(1)
                else:
                    relay.value(0)

            state["relay"] = relay.value()
            state["mode"] = mode
            print(state)

            time.sleep(1)


    _thread.start_new_thread(sensor_loop, ())


    # ------------------------------------
    # SIMPLE HTTP SERVER
    # ------------------------------------
    def serve():
        html = open("index.html").read()

        s = socket.socket()
        s.bind(("", 80))
        s.listen(5)
        print("HTTP server started")

        while True:
            conn, addr = s.accept()
            request = conn.recv(1024).decode()

            # ---------- JSON SENSOR API ----------
            if "GET /sensor" in request:
                payload = json.dumps(state)
                conn.send("HTTP/1.1 200 OK\r\nContent-Type: application/json\r\n\r\n")
                conn.send(payload)
                conn.close()
                continue

            # ---------- TOGGLE RELAY ----------
            if "GET /toggle" in request:
                relay.value(1 - relay.value())
                state["relay"] = relay.value()
                conn.send("HTTP/1.1 200 OK\r\n\r\nOK")
                conn.close()
                continue

            # ---------- CHANGE MODE ----------
            global mode
            if "/mode?set=normal" in request:
                mode = "NORMAL"
                buzzer.value(0)
                conn.send("HTTP/1.1 200 OK\r\n\r\nOK")
                conn.close()
                continue

            if "/mode?set=alert" in request:
                mode = "ALERT"
                buzzer.value(0)
                conn.send("HTTP/1.1 200 OK\r\n\r\nOK")
                conn.close()
                continue

            # ---------- SERVE HTML ----------
            conn.send("HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n")
            conn.sendall(html)
            conn.close()


    serve()

