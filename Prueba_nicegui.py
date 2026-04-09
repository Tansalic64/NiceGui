import time
from nicegui import app, ui

temperatures = []

@app.post('/sensor')
def sensor_webhook(temperature: float):
    timestamp = time.time() * 1000
    temperatures.append([timestamp, temperature])
    if len(temperatures) > 10:
        temperatures.pop(0)

@ui.page('/')
def root():
    ui.label('Sensor Dashboard')  # ← si esto no aparece, el problema es la página

    chart = ui.echart({
        'xAxis': {'type': 'time', 'axisLabel': {'hideOverlap': True}},
        'yAxis': {'type': 'value', 'min': 'dataMin'},
        'series': [{'type': 'line', 'data': [], 'smooth': True}],
    })

    def refresh():
        chart.options['series'][0]['data'] = list(temperatures)
        chart.update()

    ui.timer(1.0, refresh)

if __name__ in {"__main__", "__mp_main__"}:
    ui.run(root='/')