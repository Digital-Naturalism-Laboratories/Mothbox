---
layout: default
title: Solar and Extra Batteries
parent: External Parts
#has_children: true
nav_order: 9
---

The Mothbox has an internal battery that can sample for about 4 nights on its own (22 hours of runtime). BUT maybe you want a SUPER POWERED Mothbox that can last even longer?!

Well, it's very easy to add solar panels or extra batteries to the Mothbox!



# Add Extra Lithium Talentcell Batteries

This is quite an easy addition; much more lightweight and portable than car batteries or large solar batteries. You can just plug a DC barrel jack cable from the output of one Talentcell battery to the input port of another! Easy as that! You just need to make sure that both batteries are fully charged.

{: .important }
> All batteries need to be fully charged if you connect them.

## Build a waterproof battery pack
You can make an extra power case to connect to your Mothbox in the field very easily. You just need an additional waterproof case.
You can drill a port exactly the same as when you create the input port for your Mothbox.
![PXL_20240805_151231476 MP](https://github.com/user-attachments/assets/9a67bb58-311e-4e51-a6c2-69103a3a601c)

Add a DC barrel socket to it. Connect a barrel jack plug with a lever nut. 
![PXL_20240805_152446615 MP](https://github.com/user-attachments/assets/02c71d97-e1e1-4343-996b-fb18634b8060)

Plug it into the OUT port of an extra Talentcell battery.
![PXL_20240805_152622741 MP](https://github.com/user-attachments/assets/edac19af-413d-4602-b7c6-2588c0ead30d)

Seal up the box and plug it into the input port of your fully charged Mothbox.
![PXL_20240805_152712736 MP](https://github.com/user-attachments/assets/3cb82ef0-e8aa-4ca7-a645-bbf14e47f58c)


## Double Battery Pack?
You bet! Again just make sure all the batteries are charged up fully.
Use a DC cable jack splitter (one usually comes with your Talentcell battery!)

![PXL_20240805_152841330 MP](https://github.com/user-attachments/assets/876154ea-a71d-4012-83a8-987657f647c8)

Plug it into BOTH OUTPUTs of the batteries in your pack.

![image](https://github.com/user-attachments/assets/040055cb-8e5f-47f8-b24d-fcf754e18065)

And you are ready to have a Mothbox that can run for 66 hours! Or 12 nights!
![PXL_20240805_153000284 MP](https://github.com/user-attachments/assets/3fca0226-035c-4eb7-a036-237fb5a53ef5)

## Differentiating between 12V and 24V batteries

The easiest way to tell the difference is by looking at the back of the battery and see what voltage is listed under the input. The 24V one will say 29.4V and the 12V will say 12.6V.

<img width="526" alt="12vMBbattexample" src="https://github.com/user-attachments/assets/36432054-2f1a-49eb-9b7a-0dd037ba86fb" /> 

*Example of a 12V battery*

<img width="516" alt="24VMBbattexample" src="https://github.com/user-attachments/assets/8a49168f-a0ba-4327-a3d6-c342dab99f40" />

*Example of a 24V battery*

Another easy trick is that you'll notice the 12V batteries don't list the voltage on their sides, whereas the 24V one does. The 24V battery also has a little "groove" that sticks out further than the 12V one

<img width="524" alt="Screenshot 2025-02-27 at 1 16 54 pm" src="https://github.com/user-attachments/assets/16a80455-3187-427f-a7a0-b890889471fe" />

<img width="519" alt="Screenshot 2025-02-27 at 1 17 04 pm" src="https://github.com/user-attachments/assets/56533cd4-4ff0-45e4-8995-3fe812877641" />

A reminder that all 12V batteries are charged by a *black* charger, and all 24V batteries are charged by a *white* charger!

## More information on daisy chaining batteries

Do not charge batteries that are in parallel! It's ok to keep two batteries daisy chained together in parallel when charging *another* battery (i.e, the one in your Mothbox), but directly charging (i.e, from a wall plug) batteries in parallel can damage them. Make sure that when you are daisy chaining two or more batteries, the batteries all begin at the same charge level. 



# Add a Solar Panel

## Option 1: Portable Panel

This is also pretty easy to do! Many portable solar panels come with onboard charge controllers and regulators. Simply plug a DC barrel jack cable from your panel to the charging port.
![PXL_20240810_225301762 MP](https://github.com/user-attachments/assets/6fe86a50-f36a-453a-a169-69ff1430e684)

That's it!

![PXL_20240810_225422782 MP](https://github.com/user-attachments/assets/ea53d3fa-eea0-4b08-8bbd-a0d0955e9d77)



We talked to the Talentcell people who make the batteries. They said lots of solar panels will work, especially 18V panels up to 60Watts.** 

{: .important }
> When connecting directly to the battery, panels should be max 18V and 60 watts

Note that solar panels will often list several different voltage specifications! The best indicator for the panel's true maxium voltage is the *open-circuit voltage (Voc).* (If you see *Maximum Power Voltage (VmP),* that is **not** the panel's maximum voltage! Maximum Power Voltage is actually the voltage at which the panel produces the most power.)


## Option 2: Larger Panel with Voltage Regulator

Do you need more power? You can use a voltage regulator to connect a bigger panel! 

This type of setup has been reliable for deployments with a medium power demand, and reliable full sun on the panels. For instance, one team used this setup with a 18V 50W panel to run a Mothbox every night for 9 hours per night, at the lowest Mothbeam setting (zero switches on). The system ran fairly reliably, with enough power most days, except when there were a couple cloudy days in a row. For this setup to work reliably, your panel needs full sun (and zero shade!) for the peak charging hours each day, around 10am-2pm.

{: .important }
> Full sun is important! Even a little shade has a major impact on your panel's power generation.


Get an adjustable stepdown (buck) or stepdown/stepup voltage converter, and set it to the output voltage required for charging your battery. We recommend getting a converter which also has a current-limiting feature, because the battery's protection circuits can still trip when the current is too high (so the battery might not charge during the sunniest parts of the day). The Talentcell PB1202b 12v wants to be charged at 12.6V and 2A to avoid tripping its protection circuits.

Some teams have had good luck with XL4016-8aCC step-down current-limiting converters. These adjustable devices are cheap, they are small enough to fit in the Mothbox case, they can handle a lot of energy, and they have good heat dissipation. Before you plug your battery in, you first need to use a multimeter to measure the output voltage and current (when hooked to your panel at full sun), and turn the adjustment screws on the converter until the unit is producing the desired output voltage and current. You can connect the XL4016-8aCC converter directly to the Talentcell battery using a barrel-jack pigtail cable. 

You can use any suitable waterproof connectors to connect the solar panel to the regulator. We recommend MC4 connectors for longer-term installations; they are the most common power connectors for solar panels; they are waterproof and easily available around the world; but they are not designed for frequent connection/disconnection cycles. If you will be connecting and disconnecting frequently, like for portable setups, we recommend Anderson or XYZ connectors, which are waterproof but not easily available in many parts of the world.



## Option 3: Big Fixed Panel, Proper Charge Controller, Larger Battery

Do you need *even more power?* Eg. do you want to run your attractor lights brighter, run every night, and charge even when it is cloudy or your panel is shaded?

You can build a traditional standard solar charging system, with a large panel/panels, a solar charge controller, and a big battery! This will be more expensive, but this approach carries the major advantage that the parts are easily available all over the world, and you can easily find electricians who can work on these systems, often even in remote places.

Choose a traditional solar charging system when you need high-power and high-reliability. For example, one team is reliably running a Mothbox station every night for 6 hours at a higher MothBeam brightness (1 switch on for 2 beams) using a 150W solar panel array, a 45Ah 12V gel battery, and an MPPT charge controller.


You'll need:
* *A panel:* use a higher-powered panel if you need to charge when it is cloudy or shady; we recommend around 150W but the sky is the limit. You can also put several smaller panels in series or parallel, depending on your charge controller.
* *A battery:* You can use many types of big batteries, like car batteries or deep-discharge gel batteries! (See below.) (However, it is not possible to charge the Talentcell 12V batteries directly with a normal solar charge controller, because the Talentcell batteries already have their own charge control circuits which conflict with them. You could still charge the TalentCell batteries from the DC-output terminals of a charge controller; this can help you boost capacity in exchange for losing some charging efficiency.)
* *A charge controller:* The two main types of charge controllers are PWM which are cheap and easy to find, and MPPT which are more expensive but can be around 40% more efficient, especially under clouds or shade. Make sure your charge controller has the correct ratings to match your battery and your panels, and has a DC-output rated for at least 5 amps to power the Mothbox flash.
* *Fuses or breakers:"* important for safety! The manual for your charge controller will specify where to put fuses or breakers in the circuit (they are often built-in). It is most common to require one between the battery and the charge controller.

There are many videos and tutorials online for setting up a simple solar battery charging circuit, or you can find an electrician to set it up for you.

You can connect your Mothbox directly to your solar charge controller by wiring the Mothbox "RAW INPUT" terminals to the charge controller's "DC-out" or "load" pins. (This is better than connecting the Mothbox directly to the battery terminals, because it prevents overdischarge.)


# Big Batteries: Gel Batteries, Car Batteries, Special Solar Batteries

Especially if you do not need to be portable, you can run the Mothbox from larger batteries! You can use anything 12V to 36V, as long is it can deliver 60 (5A at 12V) watts to run the flash.

We especially recommend 12V deep-discharge Gel batteries, since they are affordable, widely available worldwide, require minimal maintenance, and compatible with most types of solar charge controllers. 

To connect the Mothbox directly to a larger battery, wire the "RAW INPUT" pins on the Mothbox circuitboard to the DC-output (or "load") pins on your charge controller. It is advisable to use a charge controller, (like a solar charge controller or regular battery controller), instead of wiring the Mothbox directly to the battery, because it will stop you from over-discharging your battery and damaging it. (You can still hook the Mothbox directly to the battery if you really want to, but you will wear down your battery much faster).

(An important gotcha is that batteries have *usable capacities*, meaning that you can only safely use a certain fraction of the capacity before damaging the battery (most commonly available), and this varies by the type of battery. For instance, gel batteries have around 50% usable capacity, while lithium is usually around 80%.)

Depending on the needs of your system (capacity vs efficiency) you can even keep the Talentcell lithium battery inside the Mothbox, and use the larger external battery to charge it. You would lose some power due to the inefficiency of this system.

{: .important }
> Use the short and thick wires, and make sure your connections are good!

Too-long or too-thin wires can cause a lot of power wastage, and potentially cause your Mothbox to brown-out. We recommend the 14awg minimum for lengths up to 5m; you can get away with 16awg for shorter runs like 2m; but thicker is better. 

Bad connections or overly-long-and-thin wiring can cause the Raspberry Pi to go into a brown-out state if the voltage drops too much (caused by the high power draw from the flash), and you will need to manually turn the power on and off to reboot it.




# Power-Over-Ethernet (PoE+ IEEE 802.3at)

It is possible power a Mothbox using Power-Over-Ethernet (PoE+)! You can run power up to 100m using standard gear, or possibly further using special hardware (with PoE+ "boost" modes). 

There are several types of power-over-ethernet. We recommend using Power-Over-Ethernet + (PoE+), also known as IEEE 802.3at. This delivers much more power than the first generation PoE (802.3af), making it much easier to run the Mothbox, while the parts are still fairly cheap and easy to find.

Using PoE+ as a power source, it is still necessary to have a battery in the Mothbox, because PoE+ cannot deliver enough current to run the flash! (When the flash is on, the Mothbox can use up to 5 amps at 12v).

To charge the battery via PoE+, you need a PoE+ splitter to separate the power from the Cat5 or Cat6 line, and a voltage step-up or step-down converter to match the Talentcell PB1202b's charging input requirements (12.6V). For instance, you can get a 24V PoE+ splitter, and use an adjustable XL4016 module to step it down to 12.6V to power the battery. 


# Brightness levels and battery life

{: .important }
> The MothBeams' brightness majorly impacts battery life!

In our experience with the regular Talentcell PB1202b 12v in the Mothbox Pro on a full charge:

* With two Mothbeams and all their switches turned off; the Mothbox can run for over 20-22 hours ;

* With two Mothbeams each having one switch (#4) turned on, the light is much brighter, but the Mothbox only tends to run around 8-9 hours.