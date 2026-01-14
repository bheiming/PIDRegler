#!/usr/bin/python
# -*- coding: utf-8 -*-
# Import der Module

import sys
import os
import time
import datetime
import csv

# 1-Wire Slave-Liste lesen
file = open("/sys/bus/w1/devices/w1_bus_master1/w1_master_slaves", "r")
w1_slaves = file.readlines()
file.close()

# Output file oeffnen
csvfile = open("buderus.csv","w")

count = 0
stoptime = datetime.datetime(2017, 5, 6, 17, 55)

while (datetime.datetime.now() < stoptime):
#while (True):

        # Zeit in Datei ausgeben
        csvfile.write(time.strftime("%d.%m.%Y %H:%M:%S"))

        # Fuer jeden 1-Wire Slave aktuelle Temperatur ausgeben
        for line in w1_slaves:

                # 1-wire Slave extrahieren
                w1_slave = line.split("\n")[0]

                # 1-wire Slave Datei lesen
                try: 
                        file = open("/sys/bus/w1/devices/" + str(w1_slave) + "/w1_slave", "r")
                except IOError:
                        time.sleep(2)
                        print("1st file open not successful-retry")
                        file = open("/sys/bus/w1/devices/" + str(w1_slave) + "/w1_slave", "r")
                filecontent = file.read()
                file.close()
                time.sleep(0.1)

                # Temperaturwerte auslesen und konvertieren
                stringvalue = filecontent.split("\n")[1].split(" ")[9]
                temperature = float(stringvalue[2:]) / 1000

                # Temperaturwerte nacheinander in eine Zeile in Datei ausgeben
                csvfile.write(";%6.2f" %temperature)

                # Temperatur auf Bildschirm ausgeben
                print(time.strftime("%d.%m.%Y %H:%M:%S"))
                print(str(w1_slave) + ":%6.2f C \n" %temperature)

        # Neue Zeilen in Datei und Bildschirm anlegen
        csvfile.write("\n")
        # Abtastzeit       
        time.sleep(60)
        print("Neue Messung")
#count = count + 1
    
# Datei schliessen
csvfile.close()
print ("Fertig ! \n")

# quit python script
sys.exit(0)
