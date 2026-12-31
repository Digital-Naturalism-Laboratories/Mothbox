---
layout: default
title: Solar, Extra Batteries, and Wired Power
parent: External Parts
#has_children: true
nav_order: 9
---

The Mothbox has an internal battery that can sample for about 4 nights on its own (22 hours of runtime, depending on settings). 

BUT maybe you want a SUPER POWERED Mothbox that can last even longer?! Or you want a long-term, semi-permanent Mothbox that stays in the field for months or years? Well, it's very easy to add solar panels or extra batteries to the Mothbox, or power it over a wired connection!



# Brightness levels and battery life

{: .important }
> The MothBeams' brightness levels have a huge impact on battery life!

One of the most important factors for your Mothbox's battery life is the brightness levels of the Mothbeams (attractor lights). You can adjust the brightness levels by flipping the tiny switches on the front of the Mothbeams.


In our testing a Mothbox Pro with the regular battery (Talentcell PB1202b 12v), at 2-minute photo intervals:

* With the standard two Mothbeams, 1 switch flipped on each (nominally 70 mA), they run about 14 hours.

* Two Mothbeams, 0 switches flipped (10 mA): a Mothbox can last 26 hours. 

* Just one mothbeam: 32 hours








# Add Extra Talentcell Lithium Batteries

Extra Talentcell batteries are an easy addition; much more lightweight and portable than car batteries or large solar batteries. You can just plug a DC barrel jack cable from the output of one Talentcell battery to the input port of another! Easy as that! You just need to make sure that both batteries are fully charged.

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



# Big Batteries: Gel Batteries, Car Batteries, etc.

Especially if you don't need to be portable, you can run the Mothbox from larger batteries! You can use any type of car battery, or most types of batteries sold for solar-charging systems. You can use anything 12V to 36V (matching the Mothbox's internal voltage regulator), as long is it can deliver burst of 60 watts (5A at 12V) to run the flash. 

For instance, many long-term Mothbox deployments use 12V deep-discharge gel batteries since they are relatively affordable, widely available worldwide, require minimal maintenance, and compatible with most types of solar charge controllers.

**Direct battery connection:** To connect the Mothbox directly to a larger battery, wire the `RAW INPUT` pins on the Mothbox circuit board to the battery terminals. 

**With a charge controller:** If you are using a solar charge controller or a regular battery charge controller, wire the DC-output (or "load") pins on your charge controller to the `RAW INPUT` pins on your Mothbox circuit board. (Using a charge controller can help prolong the lifespan of your battery by avoiding over-discharge, for batteries that don't have a built-in regulator.)

<img width="750" height="564" alt="PXL_20260507_040222602" src="https://github.com/user-attachments/assets/6c198839-1fda-4b7e-a2f5-9981ff06b028" />


Important gotcha: sometimes it is complicated to know the real usable capacity of a battery. Batteries often advertise a "nominal capacity" that is different from the "usable capacity," and this is important to know how much power you can actually get from your batteries without damaging them. This varies by the type of battery. For instance, for gel batteries the usable capacity is usually about 50% of the nominal capacity, and for lithium it usually around 80%.

Depending on the needs of your system (prioritizing storage vs efficiency) you can also keep the Talentcell lithium battery inside the Mothbox, and use the larger external battery to charge it. You would lose some power due to the inefficiency of this setup, but it still might be the best option for your project if you are more constrained by energy storage than by energy production.

{: .important }
> Use the short and thick wires, and make sure your connections are good!

Too-long or too-thin wires can cause a lot of power wastage, and potentially cause your Mothbox to brown-out. We recommend the 14awg minimum for lengths up to 5m; you can get away with 16awg for shorter runs like 2m; but thicker is better. 

Bad connections or overly-long-and-thin wiring can cause the Raspberry Pi to go into a brown-out state if the voltage drops too much (caused by the high power draw from the flash). If this happens, the Mothbox will not always start up by itself at the scheduled time. Make sure you are using wires that are thick enough!





# Add a Solar Panel

## Option 1: Small Portable Panel

This is also pretty easy to do! Many portable solar panels come with onboard charge controllers and regulators. Simply plug a DC barrel jack cable from your panel to the charging port.
![PXL_20240810_225301762 MP](https://github.com/user-attachments/assets/6fe86a50-f36a-453a-a169-69ff1430e684)

That's it!

![PXL_20240810_225422782 MP](https://github.com/user-attachments/assets/ea53d3fa-eea0-4b08-8bbd-a0d0955e9d77)



We talked to the Talentcell people who make the batteries. They said lots of solar panels will work, especially 18V panels up to 60Watts.** 

{: .important }
> When connecting directly to the battery, panels should be max 18V and 60 watts

Note that solar panels will often list several different numbers for voltage specifications! The best indicator for the panel's true maxium voltage is the *open-circuit voltage (Voc).* (If you see *Maximum Power Voltage (VmP),* that actually is **not** the panel's maximum voltage! It can go higher than that!)

{: .important }
> Full sun is important! Even a little shade has a major impact on your panel's power generation. Without a charge controller, your battery can often only charge during the sunniest parts of the day. (The panel voltage must get above the battery voltage to charge.)

*Additional tip:* Some Mothbox users have had luck using step-down voltage converters like the XL4016-8aCC to plug larger panels directly into the TalentCell PB1202b batteries. The TalentCell battery's protection circuits can still trip at 12.6V when the current is too high, so we recommend getting a converter with a current-limiting feature set to 2A. 


## Option 2: Larger Fixed Panel with Charge Controller

Do you have a longer-term project, setting up a Mothbox for longer-term monitoring? Or do you just need more power than you can get with the smaller solar panel, for using brighter lights, running your Mothbox more often, or charging when it is cloudy or the panel is shaded? 

You can build a traditional standard solar charging system, with a large panel/panels, a solar charge controller, and a big battery! This will be more expensive, but this approach carries the major advantage that the parts are easily available all over the world, and you can easily find electricians who can work on these systems, often even in remote places.

Choose a traditional solar charging system when you need high-power and high-reliability. For example, one team is reliably running a Mothbox station every night for 6 hours at a higher MothBeam brightness (1 switch on for 2 beams) using a 150W solar panel array, a 45Ah 12V gel battery, and an MPPT charge controller.

<img width="500" height="722" alt="PXL_20260511_202931535" src="https://github.com/user-attachments/assets/8b467054-1399-4d1a-9d2c-5cd92b6f8062" />

<img width="500" height="352" alt="PXL_20260511_202204506" src="https://github.com/user-attachments/assets/e261be02-88fe-4768-8b6a-2fa45bd1cfed" />



You'll need:
* *A panel:* use a higher-powered panel if you need to charge when it is cloudy or shady; we recommend around 150W but the sky is the limit. You can also put several smaller panels in series or parallel (depending on the specifications charge controller).
* *A battery:* You can use many types of big batteries, like car batteries or deep-discharge gel batteries! (See above.) (However, it is not possible to charge the Talentcell 12V batteries directly with a normal solar charge controller, because the Talentcell batteries already have their own charge control circuits which conflict with them. You could still charge the TalentCell batteries from the DC-output terminals of a charge controller; this can help you boost capacity in exchange for losing some charging efficiency.)
* *A charge controller:* The two main types of charge controllers are *PWM controllers* which are cheap and easy to find, and *MPPT controllers* which are more expensive but can be around 40% more efficient, especially under clouds or shade. Make sure your charge controller has the correct ratings to match your battery and your panels, and has a DC-output rated for at least 5 amps to power the Mothbox flash. (Note that there are many fake MPPT controllers on the market, reliable brands include Victron and LDSolar.)
* *Fuses or breakers:* important for safety! The manual for your charge controller will specify where to put fuses or breakers in the circuit (they are often built-in). It is most common to require one between the battery and the charge controller.
* Don't skimp on overly-thin wires, or you might have brown outs. *See above.*

<img width="400" height="531" alt="PXL_20260509_232334161" src="https://github.com/user-attachments/assets/612a881f-bf72-4fad-b648-e7c12dc60437" />

<img width="400" height="531" alt="PXL_20260511_164409398" src="https://github.com/user-attachments/assets/896a661b-8f54-44f8-82af-e1f6793b3530" />



There are many videos and tutorials online for setting up a simple solar battery charging circuit, or you can find an electrician to set it up for you.

You can connect your Mothbox directly to your solar charge controller by wiring the Mothbox "RAW INPUT" terminals to the charge controller's "DC-out" or "load" pins. (This is better than connecting the Mothbox directly to the battery terminals, because it prevents over-discharging the battery.)

You can use any suitable waterproof connectors to connect the solar panel and Mothbox to the charge controller. MC4 connectors are the most common power connectors for solar panels; they are waterproof and easily available around the world; (but they are not designed for frequent connection/disconnection cycles). M12 connectors can also be handy for connecting your Mothbox to power (or you can also use MC4).




# Using AC/Grid power

Is your Mothbox close to an AC power source? Great! You can run it directly from the wall power, or via an extension cord.

* **Option 1: With higher-current DC wall charger.** If your Mothbox has no battery, you can run it directly from a higher-power DC power adapter, wired to the `RAW INPUT` pins on the Mothbox board. You can use a charger supplying anywhere from 9-36V (matching the voltage regulator inside the Mothbox). However, your power adapter must be able to deliver 60 Watts for short bursts, to power the flash!

{: .important }
> You need a bigger wall charger to run the Mothbox without a battery. (The regular TalentCell charger can't supply enough current.)

* **Option 2: With internal TalentCell PB1202b battery and regular charger.** You can run the Mothbox with the TalentCell battery inside the Mothbox, and leave the regular charger plugged into the battery during operation. 


<img width="450" height="381" alt="PXL_20260401_153450246" src="https://github.com/user-attachments/assets/0b64959b-1d91-49a3-928d-37dd82cec488" />



# Power-Over-Ethernet (PoE+ IEEE 802.3at)

It is possible charge a Mothbox using Power-Over-Ethernet (PoE+)! You can send power up to 100m using standard gear, or possibly further using special hardware (with PoE+ "boost" modes). 

It is still necessary to have a battery in the Mothbox when powering it over ethernet, because PoE+ cannot deliver enough current to run the flash! (When the flash is on, the Mothbox can use up to 5 amps at 12v).

There are several types of power-over-ethernet. We recommend using Power-Over-Ethernet + (PoE+), also known as IEEE 802.3at. This delivers much more power than the first generation PoE (802.3af), making it much easier to run the Mothbox, while the parts are still fairly cheap and easy to find.

To charge the battery via PoE+, you need a PoE+ splitter to separate the power from the Cat5 or Cat6 line, and a voltage step-up or step-down converter to match the Talentcell PB1202b's charging input requirements (12.6V). For instance, you can get a 24V PoE+ splitter, and use an adjustable XL4016 module to step it down to 12.6V to charge the battery. 





