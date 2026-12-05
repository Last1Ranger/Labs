# Практические работы по компьютерным сетям

| № | Тема | Отчёт | Материалы практики |
| --- | --- | --- | --- |
| 1 | Две подсети и маршрутизатор | [PDF](01-introduction/report.pdf) · [Word](01-introduction/report.docx) | [Проект Packet Tracer](01-introduction/network.pkt) · [IOS](01-introduction/ios) · [Проверка](01-introduction/verification.txt) |
| 2–3 | VTP, VLAN, Router-on-a-Stick и DHCP | [PDF](02-03-vtp-dhcp/report.pdf) · [Word](02-03-vtp-dhcp/report.docx) | [Проект Packet Tracer](02-03-vtp-dhcp/network.pkt) · [IOS](02-03-vtp-dhcp/ios) · [Аренды и ping](02-03-vtp-dhcp/verification.txt) |
| 4 | DNS, TCP, HTTP и TLS в Wireshark | [PDF](04-traffic/report.pdf) · [Word](04-traffic/report.docx) | [Захват PCAP](04-traffic/news.pcap) · [Снимки Wireshark](04-traffic/screenshots) |
| 5 | Связь между доменами RIP, OSPF и статической маршрутизации | [PDF](05-routing/report.pdf) · [Word](05-routing/report.docx) | [Проект Packet Tracer](05-routing/network.pkt) · [IOS](05-routing/ios) · [Маршруты и ping](05-routing/verification.txt) |
| 6–7 | SSH и трансляция адресов через PAT | [PDF](06-07-nat-ssh/report.pdf) · [Word](06-07-nat-ssh/report.docx) | [Проект Packet Tracer](06-07-nat-ssh/network.pkt) · [IOS](06-07-nat-ssh/ios) · [Проверка SSH и NAT](06-07-nat-ssh/verification.txt) |

## Работа с файлами

Проекты сохранены в формате Cisco Packet Tracer 9.0.1. Скачайте нужный `network.pkt` и откройте его через **File → Open**. Текстовые файлы в `ios/` содержат команды по одному устройству на файл, включая переходы между режимами CLI и сохранение конфигурации.

В работе № 2–3 использован вариант **X = 25, Y = 78**. Native VLAN на всех транках — 103. На SW-Server и четырёх клиентах команды `show vtp status`, `show interfaces trunk` и `show vlan brief` позволяют сверить роли VTP, домен CompanyNet и распределение портов. На ПК выбран DHCP.

В работе № 6–7 устройство R99 отвечает на 8.8.8.8 внутри схемы. С PC0 команда `ssh -l admin 192.168.20.2` открывает сеанс с R0. Для развёртывания на чистом маршрутизаторе команды генерации ключа и настройки VTY включены в соответствующий файл IOS. Учётные данные в конфигурациях предназначены для учебного проекта.

Для работы № 4 откройте `news.pcap` в Wireshark. Фильтр `dns.id == 0x8a62` выделяет запрос A и ответ. Кадры 5–7 показывают установление TCP-соединения. Фильтр `http.content_type contains "image"` выбирает ответы с изображениями, а `tls.handshake.type == 2` — сообщения Server Hello.

## Что проверено

Четыре сохранённых файла PKT декодированы повторно. Проверены устройства, порты и концы кабелей, а также совпадение текущих и стартовых конфигураций. Графический Cisco Packet Tracer в этой среде недоступен. Поведение VTP в самом симуляторе не проверялось.

Сетевые испытания выполнены на отдельном стенде Linux с теми же подсетями и соединениями. В работе № 1 проверены 12 направлений, отказ интерфейса и восстановление связи. В № 2–3 восемь ПК получили аренды DHCP и прошли 56 проверок. В № 5 после обмена маршрутами RIP и OSPF прошли 56 из 56 проверок. В № 6–7 все восемь ПК получили ответы от внешнего узла, четыре маршрутизатора приняли парольный вход по SSH, а повторная проверка внутренних направлений дала 56 из 56. Журналы приложены к соответствующим работам.

Захват для № 4 записан при загрузке учебной страницы в Chromium. Снимки сделаны в Wireshark на этом захвате. Для редактирования титульных листов используйте версии Word.
