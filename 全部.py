import smtplib
from email.mime.text import MIMEText
from scapy.all import sniff
from collections import Counter
import os
import datetime

# 用于存储源IP的网络流量计数
source_counter = {}
blocked_ips = []


# 定义端口扫描检测函数
def detect_port_scan(packet):
    if packet.haslayer('IP') and packet.haslayer('TCP'):
        ip_src = packet['IP'].src
        source_counter[ip_src].append(packet['TCP'].dport)


# 定义DDoS检测函数
def detect_ddos(packet):
    if packet.haslayer('IP'):
        ip_src = packet['IP'].src
        source_counter[ip_src] += 1


# 流量捕获回调函数
def packet_callback(packet):
    detect_port_scan(packet)
    detect_ddos(packet)


import smtplib
from email.mime.text import MIMEText
from scapy.all import sniff
from collections import Counter
import os
import datetime
import subprocess  # 用于运行 Nmap 模拟攻击

# 用于存储源IP的网络流量计数
source_counter = {}
blocked_ips = []


# 定义端口扫描检测函数
def detect_port_scan(packet):
    if packet.haslayer('IP') and packet.haslayer('TCP'):
        ip_src = packet['IP'].src
        source_counter[ip_src].append(packet['TCP'].dport)


# 定义DDoS检测函数
def detect_ddos(packet):
    if packet.haslayer('IP'):
        ip_src = packet['IP'].src
        source_counter[ip_src] += 1


# 流量捕获回调函数
def packet_callback(packet):
    detect_port_scan(packet)
    detect_ddos(packet)


# 发送报警邮件函数
def send_alert(alert_message):
    msg = MIMEText(alert_message)
    msg['Subject'] = 'Intrusion Detection Alert'
    msg['From'] = 'alert@network.com'
    msg['To'] = 'admin@network.com'

    try:
        s = smtplib.SMTP('smtp.network.com')  # 更改为您自己的 SMTP 服务器
        s.sendmail('alert@network.com', 'admin@network.com', msg.as_string())
        s.quit()
        print("Alert sent!")
    except Exception as e:
        print(f"Error sending alert: {e}")


# 封锁攻击源 IP 函数（Windows 防火墙）
def block_ip(ip_address):
    os.system(f"netsh advfirewall firewall add rule name='Block IP' dir=in action=block remoteip={ip_address}")
    print(f"Blocked IP: {ip_address}")
    blocked_ips.append(ip_address)


# 捕获流量并检查 DDoS 或端口扫描
def start_packet_sniffing():
    print("Starting packet sniffing...")
    sniff(prn=packet_callback, store=0, count=100)  # 捕获100个数据包


# 检测端口扫描和 DDoS 攻击
def analyze_traffic():
    print("Analyzing traffic for intrusions...")
    alerts = []
    # 检测端口扫描
    for ip, ports in source_counter.items():
        port_counts = Counter(ports)
        if len(port_counts) > 10:  # 超过10个端口视为端口扫描
            alert_message = f"Port scan detected from IP: {ip}"
            print(alert_message)
            alerts.append(alert_message)
            send_alert(alert_message)
            block_ip(ip)  # 封锁攻击源IP

    # 检测 DDoS 攻击
    for ip, count in source_counter.items():
        if count > 100:  # 假设发送超过100个包的IP为DDoS攻击源
            alert_message = f"DDoS attack detected from IP: {ip}"
            print(alert_message)
            alerts.append(alert_message)
            send_alert(alert_message)
            block_ip(ip)  # 封锁攻击源IP

    return alerts


# 生成报告
def generate_report(alerts):
    # 定义保存报告的文件夹路径
    report_directory = r"C:\Users\duche\Desktop\recorrd"  # 需要确保此目录存在

    # 如果目录不存在，则创建目录
    if not os.path.exists(report_directory):
        os.makedirs(report_directory)

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H-%M-%S")  # 替换冒号为破折号
    report_filename = f"Intrusion_Report_{timestamp}.txt"

    # 替换文件名中的无效字符（如果有）
    report_filename = report_filename.replace(":", "-")

    # 构建完整的文件路径
    report_path = os.path.join(report_directory, report_filename)

    with open(report_path, 'w') as report_file:
        report_file.write(f"Intrusion Detection Report - {timestamp}\n\n")
        report_file.write("Detected Intrusions:\n")

        if alerts:
            for alert in alerts:
                report_file.write(f"- {alert}\n")
        else:
            report_file.write("No intrusions detected.\n")

        report_file.write("\nBlocked IP Addresses:\n")
        if blocked_ips:
            for ip in blocked_ips:
                report_file.write(f"- {ip}\n")
        else:
            report_file.write("No IPs were blocked.\n")

    print(f"Report generated and saved at: {report_path}")


# 模拟攻击：端口扫描和 DDoS
def simulate_attacks():
    # 模拟端口扫描
    print("Simulating port scan attack using Nmap...")
    nmap_port_scan = "nmap -p 80,443,8080 192.168.1.10"
    subprocess.run(nmap_port_scan, shell=True)

    # 模拟 DDoS 攻击（SYN Flood）
    print("Simulating DDoS attack using Nmap...")
    nmap_ddos = "nmap --max-rate 1000 -p 80 --open --scanflags SYN 192.168.1.10"
    subprocess.run(nmap_ddos, shell=True)


# 主程序
if __name__ == '__main__':
    simulate_attacks()  # 执行模拟攻击
    start_packet_sniffing()  # 开始捕获网络流量
    alerts = analyze_traffic()  # 分析捕获到的流量并检测攻击
    generate_report(alerts)  # 生成报告并保存到指定文件夹
