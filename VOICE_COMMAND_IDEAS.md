# 450 voice command ideas for Home Assistant

[Copyable plain-text list](VOICE_COMMAND_IDEAS.txt) · [Setup and references](#setup-and-references)

Use the room, device, and list names from your Home Assistant setup. **Assist Voice Commands** refers to commands in the integration. **Built-in Assist** commands use Home Assistant's own voice features. When a row lists a sensor, service, or script, use that setup with a custom sentence or automation.

Under **Settings → Tools → Assist**, you can check how the built-in agent matches a phrase without running it. For an idea you want to add, create a **Sentence** trigger and choose the action or spoken reply you want. [Assist developer tool](https://www.home-assistant.io/docs/tools/dev-tools/#assist-tab) · [Sentence triggers](https://www.home-assistant.io/triggers/conversation/)

Home Assistant's voice and integration guides informed the device examples. Apple's HomePod and Google's Assistant guides inspired ideas for everyday questions, routines, and announcements. [Home Assistant Assist](https://www.home-assistant.io/voice_control/) · [Apple HomePod information requests](https://support.apple.com/en-mide/guide/homepod/apd1ac8031f8/homepod) · [Apple Intercom](https://support.apple.com/en-eg/guide/homepod/apdc2e0b5480/homepod) · [Google Assistant ideas](https://support.google.com/googlehome/answer/7172842?hl=en) · [Google routines](https://support.google.com/assistant/answer/7672035?hl=en)

## Weather right now and the forecast

| # | Say this | What it uses |
| ---: | --- | --- |
| 1 | `What is the weather right now` | Assist Voice Commands |
| 2 | `What is the outside temperature` | Assist Voice Commands |
| 3 | `What does it feel like outside` | Assist Voice Commands |
| 4 | `What is the humidity outside` | Assist Voice Commands |
| 5 | `How fast is the wind blowing` | Assist Voice Commands |
| 6 | `Which way is the wind coming from` | Assist Voice Commands |
| 7 | `How strong are the wind gusts` | Assist Voice Commands |
| 8 | `How much cloud cover is there` | Assist Voice Commands |
| 9 | `What is the outdoor air pressure` | Assist Voice Commands |
| 10 | `What is the dew point outside` | Assist Voice Commands |
| 11 | `What is the visibility outside` | Assist Voice Commands |
| 12 | `What is the UV index` | Assist Voice Commands |
| 13 | `What is the forecast for today` | Assist Voice Commands |
| 14 | `What is the forecast for tomorrow` | Assist Voice Commands |
| 15 | `How hot will it get today` | Assist Voice Commands |
| 16 | `How cold will it get tomorrow` | Assist Voice Commands |
| 17 | `What is the overnight forecast` | Assist Voice Commands |
| 18 | `What is the weather tomorrow morning` | Assist Voice Commands |
| 19 | `Give me the hourly forecast` | Assist Voice Commands |
| 20 | `Give me the three day forecast` | Assist Voice Commands |
| 21 | `What is today's low temperature` | Assist Voice Commands |
| 22 | `What is tomorrow's high temperature` | Assist Voice Commands |
| 23 | `What is the weather tomorrow afternoon` | Assist Voice Commands |

## Weather and outdoor planning

| # | Say this | What it uses |
| ---: | --- | --- |
| 24 | `Will it rain today` | Assist Voice Commands |
| 25 | `How much precipitation is forecast tomorrow` | Assist Voice Commands |
| 26 | `Will it get below freezing tonight` | Assist Voice Commands |
| 27 | `What is the weather this evening` | Assist Voice Commands |
| 28 | `What is the forecast for Saturday and Sunday` | Weekend forecast automation |
| 29 | `When is the next hour with rain in the forecast` | Hourly forecast automation |
| 30 | `What is the highest rain chance before school pickup` | Hourly forecast and pickup time |
| 31 | `Will it snow during my morning commute` | Hourly commute forecast |
| 32 | `How much snow is forecast overnight` | Snowfall forecast |
| 33 | `How much rain fell here in the last 24 hours` | Rain gauge or weather history |
| 34 | `Give me the forecast at the lake cabin` | Second weather location |
| 35 | `Which day looks driest for mowing` | Multi-day forecast comparison |
| 36 | `Will winds exceed my awning limit today` | Hourly wind forecast and configured limit |
| 37 | `Is there a weather advisory for my county` | Official weather alert feed |
| 38 | `What is the local air quality index` | Air quality feed |
| 39 | `What is the pollen level today` | Pollen feed |
| 40 | `When will the UV index be highest today` | Hourly UV forecast |
| 41 | `What is the water temperature at the lake` | Lake monitoring feed |
| 42 | `Give me the local tide times for tomorrow` | Tide station feed |
| 43 | `When is the coolest part of tomorrow afternoon` | Hourly forecast comparison |
| 44 | `Will it rain tomorrow` | Assist Voice Commands |
| 45 | `How much precipitation is forecast today` | Assist Voice Commands |
| 46 | `Which hour tomorrow will be least humid` | Hourly forecast comparison |
| 47 | `When does the snow look likely to change to rain` | Hourly precipitation-type forecast |

## Sunlight, dates, and clocks

| # | Say this | What it uses |
| ---: | --- | --- |
| 48 | `What time is it` | Built-in Assist |
| 49 | `What is the date` | Built-in Assist |
| 50 | `What date is it tomorrow` | Assist Voice Commands |
| 51 | `What date was it yesterday` | Assist Voice Commands |
| 52 | `What week number is it` | Assist Voice Commands |
| 53 | `How many days are left in this month` | Assist Voice Commands |
| 54 | `How long until midnight` | Assist Voice Commands |
| 55 | `What day number of the year is it` | Assist Voice Commands |
| 56 | `What date is a week from today` | Assist Voice Commands |
| 57 | `How many days until the weekend` | Assist Voice Commands |
| 58 | `What time is sunrise` | Assist Voice Commands |
| 59 | `What time is sunset` | Assist Voice Commands |
| 60 | `What time is dawn` | Assist Voice Commands |
| 61 | `What time is dusk` | Assist Voice Commands |
| 62 | `What time is solar noon` | Assist Voice Commands |
| 63 | `Is the sun up` | Assist Voice Commands |
| 64 | `How long until sunset` | Assist Voice Commands |
| 65 | `What time are sunrise and sunset` | Assist Voice Commands |
| 66 | `How many hours of daylight will we get tomorrow` | Sunrise and sunset calculation |
| 67 | `What time is it in Tokyo` | Time zone lookup |
| 68 | `How long until sunrise` | Assist Voice Commands |
| 69 | `How high is the sun` | Assist Voice Commands |
| 70 | `Is the sun climbing or descending` | Assist Voice Commands |
| 71 | `What date is next Monday` | Assist Voice Commands |
| 72 | `What is the last day of this month` | Assist Voice Commands |
| 73 | `Is it daylight at the cabin right now` | Sun calculation for the cabin location |
| 74 | `When does the time change here` | Time zone transition data |

## Spelling, dictionary, and Wikipedia

| # | Say this | What it uses |
| ---: | --- | --- |
| 75 | `Spell accommodate` | Assist Voice Commands |
| 76 | `Use the NATO alphabet to spell coffee` | Assist Voice Commands |
| 77 | `How many letters are in Mississippi` | Assist Voice Commands |
| 78 | `Define serendipity` | Assist Voice Commands |
| 79 | `What part of speech is resilient` | Assist Voice Commands |
| 80 | `What are synonyms for resilient` | Assist Voice Commands |
| 81 | `What are antonyms for resilient` | Assist Voice Commands |
| 82 | `Use hello in a sentence` | Assist Voice Commands |
| 83 | `Is bright in the dictionary` | Assist Voice Commands |
| 84 | `What are the different meanings of bright` | Assist Voice Commands |
| 85 | `Look up aurora borealis on Wikipedia` | Assist Voice Commands |
| 86 | `Find the Wikipedia article title for aurora borealis` | Assist Voice Commands |
| 87 | `Give me the Wikipedia link for aurora borealis` | Assist Voice Commands |
| 88 | `How do you pronounce epitome` | Dictionary pronunciation audio |
| 89 | `Does affect mean the same thing as effect` | Dictionary comparison |
| 90 | `What is the origin of the word robot` | Etymology source |
| 91 | `How many syllables are in encyclopedia` | Pronunciation dictionary |
| 92 | `What rhymes with orange` | Rhyming dictionary |
| 93 | `What is the past tense of arise` | Dictionary inflection data |
| 94 | `What does I will be there soon mean in Spanish` | Translation integration |

## Timers, alarms, and reminders

| # | Say this | What it uses |
| ---: | --- | --- |
| 95 | `Set a timer for five minutes` | Built-in Assist |
| 96 | `Set a timer for ten minutes called pasta` | Built-in Assist |
| 97 | `How much time is left on the timer` | Built-in Assist |
| 98 | `Pause my timer` | Built-in Assist |
| 99 | `Resume my timer` | Built-in Assist |
| 100 | `Add two minutes to my timer` | Built-in Assist |
| 101 | `Remove one minute from the timer` | Built-in Assist |
| 102 | `Cancel my timer` | Built-in Assist |
| 103 | `Cancel all timers` | Built-in Assist |
| 104 | `Turn off the kitchen lights in five minutes` | Built-in Assist |
| 105 | `Start a home timer for five minutes` | Assist Voice Commands |
| 106 | `How much time is left on my home timer` | Assist Voice Commands |
| 107 | `Pause my home timer` | Assist Voice Commands |
| 108 | `Resume my home timer` | Assist Voice Commands |
| 109 | `Cancel my home timer` | Assist Voice Commands |
| 110 | `Wake me up at seven tomorrow morning` | Alarm automation and speaker |
| 111 | `Remind me in an hour to move the laundry` | Timed reminder automation |
| 112 | `Remind me every Thursday evening to take out recycling` | Recurring reminder automation |
| 113 | `Tell me what reminders are due today` | Reminder list or calendar |
| 114 | `Snooze the morning alarm for ten minutes` | Alarm automation with snooze |
| 115 | `Start a home timer for thirty seconds` | Assist Voice Commands |
| 116 | `Start a home timer for two hours` | Assist Voice Commands |
| 117 | `How many timers are running in the kitchen` | Timer List entity and summary |

## Calendar and daily planning

| # | Say this | What it uses |
| ---: | --- | --- |
| 118 | `What's on my calendar today` | Assist Voice Commands |
| 119 | `What's on my calendar tomorrow` | Assist Voice Commands |
| 120 | `What's on my calendar for the next seven days` | Assist Voice Commands |
| 121 | `What's on my calendar this weekend` | Assist Voice Commands |
| 122 | `What's my next calendar event` | Assist Voice Commands |
| 123 | `What's my first event tomorrow` | Assist Voice Commands |
| 124 | `How many events do I have today` | Assist Voice Commands |
| 125 | `Do I have anything scheduled tomorrow` | Assist Voice Commands |
| 126 | `Am I in a calendar event now` | Assist Voice Commands |
| 127 | `What all day events do I have today` | Assist Voice Commands |
| 128 | `What is left on my calendar today` | Assist Voice Commands |
| 129 | `What's on my calendar this afternoon` | Assist Voice Commands |
| 130 | `What's on my calendar this evening` | Assist Voice Commands |
| 131 | `What's on my calendar next workweek` | Assist Voice Commands |
| 132 | `Where is my next calendar event` | Assist Voice Commands |
| 133 | `How long until my next calendar event` | Assist Voice Commands |
| 134 | `Add the dentist appointment to my calendar for Friday at two` | Calendar creation workflow |
| 135 | `What is the first free hour on my calendar tomorrow` | Calendar gap calculation |
| 136 | `Read just my work meetings today` | Work calendar and agenda automation |
| 137 | `Give me my morning briefing` | Script with weather and agenda |
| 138 | `How many events do I have in the next seven days` | Assist Voice Commands |
| 139 | `When is the next birthday on my calendar` | Birthday calendar and event filter |

## To-do, shopping, and checklists

| # | Say this | What it uses |
| ---: | --- | --- |
| 140 | `Add buy batteries to my to do list` | Assist Voice Commands |
| 141 | `Read my task list` | Assist Voice Commands |
| 142 | `Count my open tasks` | Assist Voice Commands |
| 143 | `Check off buy batteries on my to do list` | Assist Voice Commands |
| 144 | `Add milk to my shopping list` | Built-in Assist |
| 145 | `Check off milk from my shopping list` | Built-in Assist |
| 146 | `What's on my shopping list` | Assist Voice Commands |
| 147 | `How many items are on my shopping list` | Assist Voice Commands |
| 148 | `Add sunscreen to the travel packing list` | Named to-do list exposed to Assist |
| 149 | `Read my errands list` | Named list read automation |
| 150 | `What tasks are overdue` | Assist Voice Commands with task due dates |
| 151 | `What tasks are due tomorrow` | Assist Voice Commands with task due dates |
| 152 | `Add renew the library books to my list for Friday` | To-do provider supporting due dates |
| 153 | `Move replace the air filter to my weekend list` | Task move script |
| 154 | `Reopen the task buy batteries` | Task update script |
| 155 | `How many tasks did I finish today` | Task completion history |
| 156 | `Remind me what I marked as urgent` | Priority tags or a dedicated list |
| 157 | `Add bread and eggs as separate shopping items` | Multi-item parsing script |
| 158 | `Read my leaving home checklist` | Checklist script or to-do list |
| 159 | `Tell me which aisle items are still on the shopping list` | Shopping list grouped by aisle |
| 160 | `Clear the completed items from my shopping list` | Shopping list cleanup script |

## Kitchen, laundry, and appliances

| # | Say this | What it uses |
| ---: | --- | --- |
| 161 | `Is the dishwasher running` | Dishwasher status sensor |
| 162 | `How long until the dishwasher finishes` | Dishwasher remaining-time sensor |
| 163 | `Tell me when the dishwasher finishes` | Dishwasher completion notification |
| 164 | `Is the washing machine done` | Washer cycle sensor or power monitor |
| 165 | `How long has the laundry been sitting in the washer` | Washer finish history |
| 166 | `Tell me when the dryer stops` | Dryer completion notification |
| 167 | `Is the refrigerator door open` | Door sensor |
| 168 | `How warm is the freezer` | Freezer temperature sensor |
| 169 | `Has the freezer been above its temperature limit today` | Temperature history and threshold |
| 170 | `How much water is left in the coffee machine` | Coffee machine water-level sensor |
| 171 | `Mark that I changed the refrigerator filter` | Date helper and script |
| 172 | `When did I last clean the coffee machine` | Maintenance date helper |
| 173 | `How many minutes should I add for the second tray` | Recipe notes or a kitchen calculation |
| 174 | `Read the next step in my recipe` | Recipe integration or saved steps |
| 175 | `How many servings are in tonight's meal plan` | Meal-planning data |
| 176 | `What can I cook with the ingredients in my pantry` | Pantry inventory and recipe lookup |
| 177 | `How much bread is left in the freezer` | Inventory tracker |
| 178 | `Put bananas on my shopping list if we are out` | Inventory check and shopping automation |
| 179 | `Tell me when electricity is cheapest for a wash cycle` | Tariff schedule and cycle duration |
| 180 | `Set the kitchen extractor to high` | Controllable fan or extractor script |
| 181 | `Is the oven still on` | Oven status sensor |

## Lights, switches, and plugs

| # | Say this | What it uses |
| ---: | --- | --- |
| 182 | `Turn on the kitchen lights` | Built-in Assist |
| 183 | `Turn off the kitchen lights` | Built-in Assist |
| 184 | `Set the brightness of the kitchen to fifty percent` | Built-in Assist |
| 185 | `Set the lights in the kitchen to blue` | Built-in Assist |
| 186 | `Turn on the coffee plug` | Built-in Assist |
| 187 | `Turn off the coffee plug` | Built-in Assist |
| 188 | `Are any kitchen lights on` | Built-in Assist |
| 189 | `How many kitchen lights are on` | Built-in Assist |
| 190 | `Which kitchen lights are on` | Built-in Assist |
| 191 | `Set the kitchen lights to warm white` | Color-temperature lights or scene |
| 192 | `Set the hallway lights to a gentle night level` | Dimming scene |
| 193 | `Light the path from the bedroom to the kitchen` | Multi-area lighting script |
| 194 | `Turn off the lights except the porch` | Area exclusion script |
| 195 | `Flash the hallway lamp twice` | Light effect script |
| 196 | `Make the reading lamp a little brighter` | Relative brightness script |
| 197 | `Turn off the holiday lights at bedtime` | Scheduled lighting automation |
| 198 | `Leave the stairs lit until everyone is upstairs` | Presence-aware lighting automation |
| 199 | `How long has the porch light been on` | Light state history |
| 200 | `Turn off my desk monitors and leave the desk lamp on` | Named plugs and script |
| 201 | `Restore the lighting from before movie night` | Scene snapshot and restore script |
| 202 | `Fade out the living room lights over five minutes` | Lights with transitions or dimming script |

## Scenes, routines, and accessibility

| # | Say this | What it uses |
| ---: | --- | --- |
| 203 | `Activate the movie night scene` | Built-in Assist |
| 204 | `Run the morning routine script` | Built-in Assist |
| 205 | `Start my bedtime routine` | Bedroom lighting and climate script |
| 206 | `Set up the house for guests` | Guest scene and room controls |
| 207 | `Start reading mode` | Reading lights and media scene |
| 208 | `I'm leaving home` | Departure script |
| 209 | `I'm home` | Arrival script |
| 210 | `Set the dining room for dinner` | Dining lighting scene |
| 211 | `Start quiet hours` | Volume and notification settings script |
| 212 | `Turn on late night mode` | Low pathway lighting and quiet audio |
| 213 | `Set up a video call` | Desk lighting and notification script |
| 214 | `Get the house ready for movie credits` | Post-movie lighting scene |
| 215 | `Start a 25 minute focus session` | Focus timer and notification script |
| 216 | `Take a five minute break from work` | Break reminder script |
| 217 | `Set the living room lights for a nap` | Nap scene |
| 218 | `Make the room brighter for cleaning` | Cleaning scene |
| 219 | `Turn on the guest bathroom night light` | Guest lighting script |
| 220 | `Read my evening checklist out loud` | Checklist automation and spoken response |
| 221 | `Walk me through the steps to close up for the night` | Checklist workflow |
| 222 | `Reset the downstairs rooms after the party` | Multi-area restore script |

## Climate, fans, and indoor air

| # | Say this | What it uses |
| ---: | --- | --- |
| 223 | `What is the temperature in the living room` | Built-in Assist |
| 224 | `Set the bedroom temperature to 20 degrees` | Built-in Assist |
| 225 | `Turn on the ceiling fan` | Built-in Assist |
| 226 | `Turn off the ceiling fan` | Built-in Assist |
| 227 | `Set the ceiling fan speed to fifty percent` | Built-in Assist |
| 228 | `What is the humidity in living room` | Assist Voice Commands |
| 229 | `Which room is warmest` | Room sensor comparison |
| 230 | `What's the difference between inside and outside temperature` | Indoor and outdoor sensor calculation |
| 231 | `Is the heater running or just set to heat` | Thermostat activity attribute |
| 232 | `What temperature is the thermostat set to` | Thermostat target reading |
| 233 | `Set the house to away temperature` | Climate preset or scene |
| 234 | `Set the thermostat to cool until bedtime` | HVAC mode and schedule script |
| 235 | `Restore my usual thermostat schedule` | Thermostat preset script |
| 236 | `Run the bathroom fan for ten minutes` | Fan and delayed command or script |
| 237 | `Set the fan to a quiet speed` | Fan preset or speed script |
| 238 | `What is the bedroom carbon dioxide reading` | Configured CO₂ sensor |
| 239 | `Is the air purifier filter due for replacement` | Air purifier filter sensor |
| 240 | `Set the air purifier to sleep mode` | Supported purifier preset |
| 241 | `Is the dehumidifier water tank full` | Dehumidifier tank sensor |
| 242 | `Which rooms are above my humidity limit` | Humidity sensors and configured threshold |
| 243 | `Is the thermostat schedule on hold` | Thermostat hold status |

## Blinds, curtains, and daylight

| # | Say this | What it uses |
| ---: | --- | --- |
| 244 | `Open the curtains in the living room` | Built-in Assist |
| 245 | `Close the curtains in the living room` | Built-in Assist |
| 246 | `Set the living room curtains to fifty percent` | Built-in Assist |
| 247 | `How far open are the bedroom blinds` | Cover position sensor |
| 248 | `Open the kitchen blinds a little` | Relative cover-position script |
| 249 | `Set the office blinds to block glare` | Office cover preset |
| 250 | `Close the south-facing blinds` | Cover group or exterior-facing script |
| 251 | `Open all the upstairs roller shades` | Floor-level cover group or script |
| 252 | `Tilt the dining room slats halfway` | Cover supporting tilt |
| 253 | `Raise the patio awning` | Compatible awning cover |
| 254 | `Retract the awning when the wind picks up` | Wind sensor and awning automation |
| 255 | `Close the sunny side blinds until sunset` | Cover group and Sun automation |
| 256 | `Lower the blackout shade for a nap` | Blackout cover scene |
| 257 | `Are any skylights open` | Skylight contact sensors |
| 258 | `Give the living room privacy` | Blind or curtain scene |
| 259 | `Open the shades in rooms that are occupied` | Presence and cover automation |
| 260 | `Lower the projector screen` | Projector screen cover or script |
| 261 | `Raise the bedroom shades halfway after sunrise tomorrow` | Scheduled cover automation |
| 262 | `Close the nursery shade without changing the lights` | Nursery cover script |
| 263 | `Return the shades to their normal schedule` | Cover schedule reset script |
| 264 | `Stop the bedroom shade where it is` | Cover with stop support |

## Doors, windows, water, and occupancy

| # | Say this | What it uses |
| ---: | --- | --- |
| 265 | `Is the garage door open` | Built-in Assist |
| 266 | `Which window sensors are open` | Assist Voice Commands |
| 267 | `Which door sensors are open` | Assist Voice Commands |
| 268 | `Are my leak sensors detecting water` | Assist Voice Commands |
| 269 | `Which motion sensors are active` | Assist Voice Commands |
| 270 | `Is the front door locked` | Exposed lock or lock-state sensor |
| 271 | `How long has the garage door been open` | Garage door state history |
| 272 | `Was the back door opened after bedtime` | Contact sensor history |
| 273 | `Is the sliding door open while the heat is running` | Door sensor and thermostat |
| 274 | `Which floor has a window open` | Window sensors with floor assignments |
| 275 | `What was the last door that opened` | Door activity history |
| 276 | `Is the water shutoff valve open` | Valve position sensor |
| 277 | `Which room is reporting a leak` | Leak sensors with area assignments |
| 278 | `Did the sump pump run overnight` | Pump switch or power history |
| 279 | `When did the basement motion sensor last detect motion` | Motion sensor history |
| 280 | `Is anyone in the living room right now` | Room presence sensor |
| 281 | `Is the mailbox flag up` | Mailbox sensor |
| 282 | `Was a package detected on the porch today` | Package-detection event history |
| 283 | `Are the exterior doors closed for the night` | Checklist of contact sensors |
| 284 | `Close the garage door after I leave the driveway` | Compatible garage cover and departure automation |

## Music, media, and television

| # | Say this | What it uses |
| ---: | --- | --- |
| 285 | `Pause the music in the living room` | Built-in Assist |
| 286 | `Resume the music in the living room` | Built-in Assist |
| 287 | `Set the living room volume to thirty percent` | Built-in Assist |
| 288 | `Mute the TV` | Built-in Assist |
| 289 | `Skip to the next track in the kitchen` | Built-in Assist on compatible media |
| 290 | `Go back to the previous track in the office` | Built-in Assist on compatible media |
| 291 | `Unmute the living room TV` | Built-in Assist on compatible media |
| 292 | `What song is playing in the kitchen` | Media title attribute |
| 293 | `Play the audiobook I was listening to yesterday` | Player with playback history |
| 294 | `Play my cooking playlist in the kitchen` | Searchable media service or playlist script |
| 295 | `Play the local news station on the bedroom speaker` | Radio stream preset |
| 296 | `Play rain sounds in the nursery` | Audio file or media-service preset |
| 297 | `Pause the bedroom speaker in twenty minutes` | Built-in Assist delayed command on compatible media |
| 298 | `Continue my podcast on the office speaker` | Playback transfer script |
| 299 | `Play the same music in the kitchen and dining room` | Compatible multi-room group |
| 300 | `Set the TV to the game console input` | Media source selector |
| 301 | `Enable subtitles on the living room TV` | TV player supporting subtitle controls |
| 302 | `Quit the photo slideshow` | Display player script |
| 303 | `Restart the current track` | Playback seek support |
| 304 | `Set the downstairs speakers to a comfortable evening volume` | Multi-player volume preset |

## Announcements and notifications

| # | Say this | What it uses |
| ---: | --- | --- |
| 305 | `Play the lunch announcement on the office speaker` | Targeted Assist Satellite announcement |
| 306 | `Broadcast that the car is ready` | Built-in Assist broadcast with voice satellites |
| 307 | `Play the visitor announcement on the upstairs speakers` | Floor-targeted announcement script |
| 308 | `Tell the garage speaker to announce that the door is open` | Fixed satellite announcement script |
| 309 | `Read the house status on this speaker` | Status script and spoken response |
| 310 | `Flash the living room lights when the timer ends` | Timer finish automation |
| 311 | `Show a message on the hallway display when the washer is done` | Appliance sensor and display integration |
| 312 | `Notify my phone when the vacuum gets stuck` | Vacuum error trigger and phone notifications |
| 313 | `Send me a copy of the shopping list` | To-do list and phone notification |
| 314 | `Send my next appointment details to my phone` | Calendar data and phone notification |
| 315 | `Tell me what Home Assistant alerts are active` | Notification summary automation |
| 316 | `Quiet household announcements for an hour` | Temporary notification mute helper |
| 317 | `Restore household notifications` | Notification controls script |
| 318 | `Let me know when the mailbox opens today` | Contact sensor and phone notification |
| 319 | `Alert me if the fridge door is left open` | Door sensor and threshold automation |
| 320 | `Notify me if the washing machine still hasn't finished by nine` | Appliance deadline automation |
| 321 | `Send a button to my phone so I can confirm the guest lights` | Actionable push notification |
| 322 | `Show a porch camera snapshot on my tablet` | Camera event and registered tablet |
| 323 | `Play the doorbell chime inside` | Chime or speaker media script |
| 324 | `Ring my phone so I can find it` | Registered device notification or find-my-device integration |
| 325 | `Tell me when the doorbell rings while I am in the workshop` | Doorbell trigger and workshop speaker |

## Vacuuming, household equipment, and maintenance

| # | Say this | What it uses |
| ---: | --- | --- |
| 326 | `Start rover` | Built-in Assist |
| 327 | `Return rover to base` | Built-in Assist |
| 328 | `Vacuum only the kitchen` | Compatible robot vacuum with room mapping |
| 329 | `Pause the robot vacuum` | Vacuum supporting pause |
| 330 | `Resume the cleaning run` | Vacuum supporting resume |
| 331 | `Vacuum the entryway twice` | Vacuum supporting room repeats |
| 332 | `Skip the guest room on today's cleaning run` | Vacuum room-selection script |
| 333 | `Has the vacuum cleaned the kitchen today` | Room-cleaning history |
| 334 | `What is the robot vacuum's battery level` | Vacuum battery sensor |
| 335 | `How much space is left in the vacuum dustbin` | Vacuum with a bin-capacity sensor |
| 336 | `When was the vacuum brush last replaced` | Maintenance date helper |
| 337 | `Tell me when the vacuum has docked` | Vacuum docking trigger |
| 338 | `Run the vacuum after the last person leaves` | Presence and cleaning automation |
| 339 | `What is the air purifier filter life` | Filter remaining-life sensor |
| 340 | `Log that I replaced the furnace filter` | Maintenance date helper |
| 341 | `When is the next furnace filter change due` | Maintenance schedule |
| 342 | `How long has the water softener been running this cycle` | Water softener cycle sensor |
| 343 | `What is the current water heater temperature` | Water heater temperature entity |
| 344 | `Is the printer out of paper` | Printer status integration |
| 345 | `Which maintenance tasks are due this month` | Household maintenance calendar or tasks |
| 346 | `When did the robot vacuum last report an error` | Vacuum error history |

## Energy, solar, EV, and batteries

| # | Say this | What it uses |
| ---: | --- | --- |
| 347 | `How much power is the house using right now` | Whole-home power sensor |
| 348 | `How much electricity have we used today` | Energy dashboard sensor or utility meter |
| 349 | `How much electricity did we draw from the grid today` | Grid import meter |
| 350 | `How much energy went back to the grid today` | Grid export meter |
| 351 | `How much solar power are we generating right now` | Solar inverter power sensor |
| 352 | `How much solar energy did we produce today` | Solar energy meter |
| 353 | `Are we running on solar or drawing power from the grid` | Grid and solar power comparison |
| 354 | `How full is the home battery` | Battery state-of-charge sensor |
| 355 | `Is the home battery charging or discharging` | Battery power or inverter sensor |
| 356 | `When is the next off-peak power period` | Tariff schedule |
| 357 | `How much power is the desk setup using` | Power-monitoring plug |
| 358 | `Which of my monitored appliances is using the most power` | Appliance power sensors |
| 359 | `Compare today's electricity use with yesterday` | Daily energy meter history |
| 360 | `How much gas have we used this month` | Gas utility meter |
| 361 | `How much water has the house used today` | Water utility meter |
| 362 | `Is the car plugged in` | EV charging integration |
| 363 | `What is the car's battery percentage` | EV battery sensor |
| 364 | `How long until the car reaches its charging target` | EV estimated charge finish sensor |
| 365 | `Pause car charging until off-peak hours` | Supported charger and tariff-aware script |
| 366 | `Which devices have low batteries` | Assist Voice Commands |
| 367 | `How much electricity did the car use on its last charge` | EV charger session data |

## Garden, irrigation, and water

| # | Say this | What it uses |
| ---: | --- | --- |
| 368 | `How dry is the front garden soil` | Soil moisture sensor |
| 369 | `How warm is the raised bed soil` | Soil temperature sensor |
| 370 | `Is the garden due for watering` | Soil moisture and watering rules |
| 371 | `When did the back garden last get watered` | Irrigation history |
| 372 | `What is the next watering time` | Irrigation schedule |
| 373 | `Run the vegetable bed drip line for five minutes` | Irrigation controller and timed script |
| 374 | `Stop irrigation for every zone` | Irrigation controller |
| 375 | `Skip tonight's watering` | Irrigation schedule override |
| 376 | `Pause watering while we have a rain delay` | Rain delay helper |
| 377 | `Which irrigation zones are running right now` | Irrigation zone states |
| 378 | `How much water does the rain barrel have` | Tank level sensor |
| 379 | `Is the greenhouse warmer than my target` | Greenhouse climate sensor |
| 380 | `Open the greenhouse vent to its normal daytime position` | Compatible greenhouse vent cover |
| 381 | `Tell me when the greenhouse cools down enough to close the vent` | Temperature threshold automation |
| 382 | `What is the pool water temperature` | Pool temperature sensor |
| 383 | `Is the pool circulation pump running` | Pump state sensor |
| 384 | `When did the irrigation valve last report a fault` | Irrigation fault history |
| 385 | `How much water did we use in the garden this week` | Irrigation flow meter or helper |
| 386 | `Warn me if a watering zone stays on past its limit` | Valve timeout automation |
| 387 | `When is the next frost risk for the seedlings` | Overnight temperature threshold and forecast |
| 388 | `Switch the garden to its winter watering schedule` | Seasonal irrigation preset |

## Travel, transit, and local information

| # | Say this | What it uses |
| ---: | --- | --- |
| 389 | `How long would it take to drive to work now` | Travel-time integration |
| 390 | `How much longer is my commute than usual` | Travel-time history and comparison |
| 391 | `What time should I leave for my next appointment` | Calendar location and traffic estimate |
| 392 | `When is the next scheduled bus downtown` | Regional transit or GTFS feed |
| 393 | `Is my usual train running late` | Real-time transit feed |
| 394 | `Is the bus running on a weekend timetable today` | Transit schedule and service calendar |
| 395 | `Is there a traffic delay on my school route` | Travel-time integration and route baseline |
| 396 | `How long will it take me to walk to the train station` | Walking directions service |
| 397 | `Give me tomorrow morning's commute briefing` | Traffic, weather and calendar script |
| 398 | `Read the departure board for my saved flight` | Flight status feed |
| 399 | `Has my saved flight changed gates` | Flight status event alert |
| 400 | `Where did I park the car` | Vehicle location or last parked location |
| 401 | `Is my phone currently in the home zone` | Device tracker and zone |
| 402 | `Is everyone in the household home` | Consenting household presence trackers |
| 403 | `Tell me when a household member reaches the home zone` | Zone arrival automation |
| 404 | `Which recycling bin goes out this week` | Local collection calendar |
| 405 | `When is the next city holiday` | Local holiday calendar |
| 406 | `Is the library open right now` | Verified business-hours schedule |
| 407 | `When does the farmers' market open next` | Saved market schedule |
| 408 | `Do I have enough time to catch the next bus on foot` | Live departure and walking time comparison |

## Smart-home diagnostics and device status

| # | Say this | What it uses |
| ---: | --- | --- |
| 409 | `Which monitored sensors are unavailable` | Assist Voice Commands |
| 410 | `Read the sensor named Basement Humidity` | Assist Voice Commands |
| 411 | `Is the upstairs access point reporting online` | Router or network device monitor |
| 412 | `How many connected devices are on the guest network` | Router client-count sensor |
| 413 | `How long has the internet been down` | Internet health sensor and history |
| 414 | `When was the last speed test` | Speed test sensor |
| 415 | `What is the latest internet download speed` | Speed test sensor |
| 416 | `How many backups have run this week` | Backup history |
| 417 | `When was my last successful Home Assistant backup` | Backup status entity |
| 418 | `Are there any pending Home Assistant updates` | Update entities |
| 419 | `What Home Assistant version is running` | Version sensor |
| 420 | `How much free storage does Home Assistant have` | System Monitor sensor |
| 421 | `What is the current CPU temperature` | Host system sensor |
| 422 | `Which device last joined the Zigbee network` | Zigbee device registry or activity history |
| 423 | `Is the Zigbee coordinator reporting online` | Zigbee coordinator status |
| 424 | `Has any sensor stopped sending new readings for more than a day` | Timestamp or freshness automation |
| 425 | `Which battery sensors report below twenty percent` | Battery grouping and threshold |
| 426 | `How long since the living room speaker last connected` | Media player availability history |
| 427 | `Which requests can I use with this voice assistant` | Help script with favorite phrases |
| 428 | `Tell me which garage automation ran most recently` | Automation history or logbook |
| 429 | `How many devices have firmware updates available` | Device update entities |

## Calculations, learning, and general information

| # | Say this | What it uses |
| ---: | --- | --- |
| 430 | `What is fifteen percent of forty eight dollars` | Calculator script |
| 431 | `Split seventy five dollars between three people` | Calculator script |
| 432 | `How many milliliters are in two US cups` | Unit converter |
| 433 | `Convert 350 degrees Fahrenheit to Celsius` | Assist Voice Commands |
| 434 | `How many tablespoons are in a quarter cup` | Assist Voice Commands |
| 435 | `What is nine times seven` | Calculator script |
| 436 | `Halve a recipe that calls for three cups of flour` | Recipe scaling calculator |
| 437 | `Scale a four serving recipe to six servings` | Recipe scaling calculator |
| 438 | `How long will a ten kilometer walk take at five kilometers per hour` | Distance-time calculator |
| 439 | `How far is the Earth from the Moon on average` | Curated facts or knowledge lookup |
| 440 | `What happened on this day in history` | Historical feed |
| 441 | `What is the current phase of the Moon` | Moon phase integration |
| 442 | `When is the next full moon` | Astronomy data |
| 443 | `What was the result of the last game for my favorite team` | Sports feed |
| 444 | `When does my favorite team play next` | Sports schedule feed |
| 445 | `Read the top local news headlines` | Chosen local news feed |
| 446 | `Give me the latest episode of my favorite science podcast` | Podcast feed |
| 447 | `Give me a five question geography quiz` | Quiz script or content source |
| 448 | `Read this week's library book due dates` | Library account integration |
| 449 | `What song should we practice next from my playlist` | Saved rehearsal playlist |
| 450 | `What is the difference in time between here and London` | Time zone conversion |

## Setup and references

- **Built-in Assist.** Start with the built-in sentences for device control, scenes, scripts, basic media playback, named to-do lists, current weather, and the date and time. Substitute your own names, expose the relevant entities in **Settings → Voice assistants → Expose**, and add aliases for names you naturally say. Assist can infer the area for eligible built-in commands from the satellite you speak to. [Built-in sentences](https://www.home-assistant.io/voice_control/builtin_sentences/) · [Entity exposure](https://www.home-assistant.io/voice_control/voice_remote_expose_devices/) · [Aliases and room context](https://www.home-assistant.io/voice_control/aliases/)
- **Custom phrases and replies.** Under **Settings → Automations & scenes**, use a **Sentence** trigger and enter one or more ways to ask. Use `[optional words]` and `(one wording|another wording)` for variants. Use a wildcard such as `{item}` to pass text to an action or reply through `trigger.slots.item`. Add **Set conversation response** to return a templated answer. Sentence triggers take precedence over overlapping built-in phrases. Test in typed Assist first, then on the intended device. For unrestricted names or dictation, try a general speech-to-text engine such as Whisper. [Sentence trigger](https://www.home-assistant.io/triggers/conversation/) · [Set conversation response](https://www.home-assistant.io/actions/set_conversation_response/) · [Local speech-to-text options](https://www.home-assistant.io/voice_control/voice_remote_local_assistant/)
- **Voice timers and announcements.** Native voice timers require a timer-capable satellite and belong to the device where they start. Use a Timer helper and a sentence-triggered automation for countdowns launched from typed Assist or for household reminders with completion actions. A supported satellite can also play a targeted announcement or ask a question and return the answer to an automation. [Voice timers](https://www.home-assistant.io/voice_control/builtin_sentences/#timers) · [Timer helpers](https://www.home-assistant.io/integrations/timer/) · [Assist Satellite actions](https://www.home-assistant.io/integrations/assist_satellite/#list-of-actions)

### Integrations for custom commands

- **Calendars and tasks.** Connect a local or external calendar and use `calendar.get_events` in an automation to speak a date range or the next appointment. Event creation requires a calendar that supports writes. Assist already supports adding, completing, and removing items on named to-do lists. Use `todo.get_items` for spoken list summaries. Due dates and descriptions depend on what the list supports. [Calendar integration](https://www.home-assistant.io/integrations/calendar/) · [Built-in list commands](https://www.home-assistant.io/voice_control/builtin_sentences/#lists) · [To-do actions](https://www.home-assistant.io/integrations/todo/#list-of-actions) · [To-do item fields](https://www.home-assistant.io/actions/todo.add_item/)
- **Energy.** Use data from a compatible meter, inverter, or smart plug for spoken answers about present power, today's usage, or solar production. A Utility Meter helper can track usage on a daily or monthly cycle from a source sensor. Cost or tariff answers also need rate data. [Energy management](https://www.home-assistant.io/docs/energy/) · [Utility Meter](https://www.home-assistant.io/integrations/utility_meter/)
- **Travel and weather.** Use a GTFS sensor for the next scheduled transit departure, a regional live feed for delays where available, or Waze Travel Time for a configured driving route. Use `weather.get_forecasts` with a weather provider for a custom forecast briefing. Forecast intervals and fields depend on the provider. [GTFS](https://www.home-assistant.io/integrations/gtfs/) · [Example live transit integration](https://www.home-assistant.io/integrations/hvv_departures/) · [Waze Travel Time](https://www.home-assistant.io/integrations/waze_travel_time/) · [Forecast action](https://www.home-assistant.io/actions/weather.get_forecasts/)
- **Media and notifications.** Playback by title needs a player that can search for that media type. With a Music Assistant server and the corresponding integration, custom automations can find music, transfer a queue, or play a spoken announcement. With the Home Assistant Companion app, an automation can send a phone notification with buttons and handle the button press as a follow-up event. [Built-in media commands](https://www.home-assistant.io/voice_control/builtin_sentences/#media-player) · [Music Assistant](https://www.home-assistant.io/integrations/music_assistant/) · [Actionable notifications](https://companion.home-assistant.io/docs/notifications/actionable-notifications/)
