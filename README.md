# Home Assistant Pion Power EV Charger Integration

This integration adds support for [Pion Power](https://www.pionpowertech.com/)
EV chargers that connect to WiFi and send their data to the Internet.

If you can sign in and see your charger and its data in the
[Pion Power Web UI](https://evcharger.pionpower.ca/PionPowerCustomer/#/login),
then this integration should work.

## Controls and Actions

The integration provides Start charging and Stop charging button entities for
each configured charger. Set the charge current (6-40 amps) and charge duration
(1-24 h) number entities before pressing Start charging. The defaults are the
charger's reported maximum current (or 6 amps if unavailable) and 24 hours;
changed values are restored after a Home Assistant restart.

For scripting, there are `start_charge` and `stop_charge` actions.

## Caution

This integration uses the same APIs as the web UI, and the web
UI only allows one session at a time for a given email address. If you
want to be able to use the web UI and this integration, create a second
Pion Power account using a different email, then share your charger
with the new account. Use one account for this integration and the other
when accessing the web UI.

# Installation

Home Assistant version 2026.3.2 or newer is required.

This code is still a work-in-progress, so it's not yet part of the
[Home Assistant Marketplace](https://www.hacs.xyz/) and needs to be
manually added to the list of marketplace integrations.

The Marketplace was previously known as the Home Assistant Community Store,
or "HACS", but was renamed in Home Assistant version 2026.11.

Adding the repository to Marketeplace is a one-time task, and can be done by clicking the button below:

[![Open your Home Assistant instance and open a repository in the Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=rosenqui&repository=pion_power_evcharger&category=integration)

Once the repository has been added, Marketplace will keep the component up to date.

# GreenMiles Reward Program

One of the most attractive features of Pion Power EV chargers is Pion's
[GreenMiles](https://greenmiles.rosenquist.com/) program. It's a rebate
program that pays you to charge your vehicle, at a base rate of 10¢/kWh, and
possibly more when seasonal promotions are active and conditions
are met. If you're not already a member of the GreenMiles program,
use the Pion Power Mobile app to sign up. Use the code **200BONUS** at sign-up
time to get an extra 200 points right from the start - equivalent
to $20 in reward value!
