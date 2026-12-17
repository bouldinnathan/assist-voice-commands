# Assist Voice Commands

Add 129 ready-to-use English voice requests to Home Assistant Assist, then add your own from the integration page. The catalog below also includes 40 built-in requests, for 169 requests with three examples each.

The bundled requests accept more wording than the examples below. Try asking in your own words or adding “please,” “could you please,” or “would you.” For example, “Could you please show me what's on my calendar today?” and “Look up the definition of resilient for me” both work.

For more ideas, see the [450-command catalog](VOICE_COMMAND_IDEAS.md) or copy phrases from the [plain-text list](VOICE_COMMAND_IDEAS.txt).

## Install the integration

### Install from a ZIP

Extract `assist-voice-commands-1.3.0.zip` into the Home Assistant configuration folder, the folder containing `configuration.yaml`. The archive puts the integration in `custom_components/assist_voice_commands`. In the Home Assistant terminal, run this command from the directory containing the ZIP.

```bash
unzip assist-voice-commands-1.3.0.zip -d /config
```

Restart Home Assistant. Open **Settings → Devices & services → Add integration**, search for **Assist Voice Commands**, and select the entities you want to use. You can change these later using **Reconfigure**. The integration uses the standard Home Assistant Assist pipeline. [Custom integration installation](https://www.home-assistant.io/integrations/marketplace/)

### Install from Home Assistant Marketplace

Go to **Settings → Marketplace → Add from link** and paste `https://github.com/bouldinnathan/assist-voice-commands`. Select **Integration** as the category and install **Assist Voice Commands**. Restart Home Assistant, then add and configure the integration under **Devices & services**. [Marketplace repository requirements](https://contributors.home-assistant.io/marketplace/reference/repository-structure/)

### Switch from the original YAML package

Move the old package file out of the loaded `packages` directory or remove its explicit include. If you entered the original commands as individual automations, disable those automations. Then reload Home Assistant and add the integration. This avoids registering each sentence twice. Re-enter your weather, calendar, and shopping list settings in the integration form.

## Add or change a voice request

Open **Settings → Devices & services → Assist Voice Commands**.

- Choose **Add voice command** to set new phrases, a spoken reply, a Home Assistant script, or both a reply and a script. Enter one phrase per line. For example, add `start my morning routine` and choose your morning routine script.
- Choose **Add phrases to a bundled request** to give an existing request another way to ask. Choose **Define a word** and add `look up the meaning of {word}`. Keep the matching wildcard for spelling and dictionary (`{word}`), Wikipedia (`{topic}`), named sensors (`{sensor}`), and room humidity (`{room}`).
- Use the menu for a saved command or phrase set to edit or remove it. Changes take effect after the integration reloads automatically.

Open English Assist and type a phrase to test it. Spelling, dictionary, Wikipedia, named sensor, and room phrases with an arbitrary word or name work with typed Assist or a general speech-to-text engine such as Whisper.

## Spelling, timers, and to-do lists

- **Spelling.** Try “How do you spell accommodate?” or “Use the NATO alphabet to spell coffee.” Assist spells the word it heard, so you can type the word to check a homophone or an unusual name. [Speech-to-text options](https://www.home-assistant.io/voice_control/voice_remote_local_assistant/)
- **Voice timers.** On a timer-capable voice satellite, try “Set a timer for five minutes” or “Set a ten-minute timer called pasta.” You can ask for the remaining time, pause, resume, or cancel using the built-in Home Assistant commands. If your assistant has an AI conversation agent, turn on **Prefer handling commands locally** to give the built-in commands first chance to run. [Built-in voice timers](https://www.home-assistant.io/voice_control/builtin_sentences/#timers) · [Assist setup](https://www.home-assistant.io/voice_control/)
- **Home timer helper.** To start a countdown from typed Assist or a device without voice timers, create a **Timer** helper in **Settings → Devices & services → Helpers**, then select it as **Home timer helper** under **Assist Voice Commands → Reconfigure**. Say “Start a home timer for five minutes.” You can check, pause, resume, or cancel that helper by saying “home timer.” Its completion can trigger a Home Assistant automation. [Timer helpers](https://www.home-assistant.io/integrations/timer/)
- **To-do lists.** Select an existing list as **Default to-do list** under **Assist Voice Commands → Reconfigure**. Say “Add buy batteries to my to-do list,” “Read my task list,” or “Check off buy batteries on my to-do list.” The selected list must support additions and edits for those requests. Create a **Local To-do** list if you need one. [To-do list services](https://www.home-assistant.io/integrations/todo/) · [Local To-do](https://www.home-assistant.io/integrations/local_todo/)

## Install the original YAML package

If you already installed an earlier version, update the same package file and carry over your weather, calendar, and shopping entity IDs. Check the configuration and reload **Automations** under **Developer tools → YAML**. Use the steps below for a first install. [Reload automations](https://www.home-assistant.io/actions/automation.reload)

1. Copy the contents of [assist_voice_commands.yaml](custom_components/assist_voice_commands/assist_voice_commands.yaml) into `packages/assist_voice_commands.yaml` in the same configuration directory as `configuration.yaml`. Create the `packages` folder if needed.
2. If you do not already load that folder, add the following to `configuration.yaml`. If you have a `homeassistant:` section, add the `packages:` setting inside it. If you already maintain a named package mapping, add `assist_voice_commands: !include packages/assist_voice_commands.yaml` to that mapping. [Home Assistant package setup](https://www.home-assistant.io/docs/configuration/packages/)

   ```yaml
   homeassistant:
     packages: !include_dir_named packages
   ```

3. Update `calendar_entity: calendar.home` in the package to the calendar you want Assist to read. The package uses `weather.forecast_home` when available, otherwise the first available weather entity. In a home with multiple weather providers, set `weather_entity` at the top of the package to the exact entity ID you want. If your shopping list uses a different entity, update `shopping_entity: todo.shopping_list`. Set `todo_entity` for to-do commands and `timer_entity` for home timer commands. Entity IDs are visible under **Developer tools → States**.
4. Run **Developer tools → YAML → Check configuration**, then restart Home Assistant. Open English Assist and type “what time is sunset”, “define resilient”, or “what's on my calendar tomorrow” to try it. [Home Assistant developer tools](https://www.home-assistant.io/docs/tools/dev-tools/)

### Optional HA-MCP updates for the original YAML package

Marketplace installations run and update directly through Home Assistant. If you already use HA-MCP to manage the original YAML package, you can use its file tools to update the package while keeping your entity IDs. [HA-MCP file and YAML tools](https://github.com/homeassistant-ai/ha-mcp/blob/master/docs/FAQ.md#custom-component-ha_mcp_tools)

### What the requests use

- **Home sensors.** Create a label named `Assist status` under **Settings → Areas, labels & zones** and apply it directly to the sensor entities you want Assist to describe. For room humidity, assign the humidity sensor to its room. Battery requests use the sensor's own low-battery flag or a reading of 20 percent or less. Replies are limited to five results and include a count of any additional results. [Labels](https://www.home-assistant.io/docs/organizing/labels/) · [Binary sensor classes](https://www.home-assistant.io/integrations/binary_sensor/)

- **Weather and sunlight.** Weather readings, daily forecasts, and hourly forecasts depend on what your weather provider supplies. The daily rain questions report the provider's chance of precipitation, which can also include snow. Evening means 6 p.m. to midnight. Overnight means 6 p.m. through 6 a.m. the next morning. The freezing check uses the lowest temperature in the available overnight forecast. Sunrise, sunset, dawn, and dusk come from `sun.sun` and report the next occurrence using Home Assistant's location and time zone. [Weather integration](https://www.home-assistant.io/integrations/weather/) · [Sun integration](https://www.home-assistant.io/integrations/sun/)
- **Calendar and shopping.** The seven-day agenda includes today. On Saturday and Sunday, “this weekend” includes the current Saturday and Sunday. “Next event” searches up to 30 days ahead. Assist reads up to five calendar entries or ten unchecked shopping items and reports how many more there are. [Calendar action](https://www.home-assistant.io/actions/calendar.get_events/) · [To-do list integration](https://www.home-assistant.io/integrations/todo/)
- **Spelling and lookups.** Spelling reads back the word or name Assist heard, so homophones depend on the transcription. Use typed Assist or a general speech-to-text engine such as Whisper for arbitrary words and topics. Dictionary and Wikipedia requests send just the requested term to their respective public APIs and need internet access. The Wikipedia link is easiest to copy from typed Assist. [Local speech-to-text options](https://www.home-assistant.io/voice_control/voice_remote_local_assistant/) · [Free Dictionary API](https://dictionaryapi.dev/) · [Wikipedia search API](https://www.mediawiki.org/wiki/API:Search)
- **Built-in commands.** Substitute the names of your own rooms, devices, scenes, and scripts, and expose the corresponding entities to Assist. Use a timer-capable Assist device for the countdown timer commands. For the thermostat example, substitute a comfortable value in your system's units. Use the Shopping List integration for the two built-in shopping commands. [Built-in Assist sentences](https://www.home-assistant.io/voice_control/builtin_sentences/) · [Built-in intent handlers](https://contributors.home-assistant.io/core/internals/built-in-intents/)

## Custom requests

### Current weather

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 1 | Current weather | `what is the weather right now`<br>`how is the weather outside`<br>`give me the current weather` |
| 2 | Outdoor temperature | `what is the outside temperature`<br>`how warm is it outside`<br>`how many degrees is it outside` |
| 3 | Feels-like temperature | `what does it feel like outside`<br>`what is the feels like temperature`<br>`give me the apparent temperature outside` |
| 4 | Outdoor humidity | `what is the humidity outside`<br>`how humid is it outside`<br>`give me the outdoor humidity` |
| 5 | Wind speed | `how fast is the wind blowing`<br>`what is the wind speed`<br>`tell me the current wind speed` |
| 6 | Wind direction | `which way is the wind coming from`<br>`what is the wind direction`<br>`where is the wind coming from` |
| 7 | Wind gusts | `how strong are the wind gusts`<br>`what is the wind gust speed`<br>`give me the current wind gusts` |
| 8 | Cloud cover | `how much cloud cover is there`<br>`what is the cloud cover`<br>`give me the current cloud cover` |
| 9 | Air pressure | `what is the outdoor air pressure`<br>`what is the barometric pressure`<br>`give me the outside pressure` |
| 10 | Dew point | `what is the dew point outside`<br>`give me the current dew point`<br>`tell me the outdoor dew point` |
| 11 | Visibility | `what is the visibility outside`<br>`how far can I see outside`<br>`give me the current weather visibility` |
| 12 | UV index | `what is the UV index`<br>`how high is the UV index`<br>`give me the current UV index` |

### Weather forecast

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 13 | Today's forecast | `what is the forecast for today`<br>`give me today's weather forecast`<br>`how will the weather be today` |
| 14 | Today's high | `what is today's high temperature`<br>`how hot will it get today`<br>`what is the high for today` |
| 15 | Today's low | `what is today's low temperature`<br>`how cold will it get today`<br>`what is the low for today` |
| 16 | Today's chance of precipitation | `will it rain today`<br>`what is the chance of rain today`<br>`what is today's chance of precipitation` |
| 17 | Tomorrow's forecast | `what is the forecast for tomorrow`<br>`give me tomorrow's weather forecast`<br>`how will the weather be tomorrow` |
| 18 | Tomorrow's high | `what is tomorrow's high temperature`<br>`how hot will it get tomorrow`<br>`what is the high for tomorrow` |
| 19 | Tomorrow's low | `what is tomorrow's low temperature`<br>`how cold will it get tomorrow`<br>`what is the low for tomorrow` |
| 20 | Tomorrow's chance of precipitation | `will it rain tomorrow`<br>`what is the chance of rain tomorrow`<br>`what is tomorrow's chance of precipitation` |
| 21 | Next three forecast hours | `give me the hourly forecast`<br>`what's the weather for the next three hours`<br>`how will the weather change over the next three hours` |
| 22 | Three-day outlook | `give me the three day forecast`<br>`what's the weather for the next three days`<br>`tell me the three day weather outlook` |

### Sunrise and sunset

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 23 | Next sunrise | `what time is sunrise`<br>`when is the next sunrise`<br>`when will the sun come up` |
| 24 | Next sunset | `what time is sunset`<br>`when is the next sunset`<br>`when will the sun go down` |
| 25 | Next dawn | `what time is dawn`<br>`when is the next dawn`<br>`when does morning twilight begin` |
| 26 | Next dusk | `what time is dusk`<br>`when is the next dusk`<br>`when does evening twilight end` |
| 27 | Next solar noon | `what time is solar noon`<br>`when is the next solar noon`<br>`when will the sun be highest` |
| 28 | Whether the sun is up | `is the sun up`<br>`is the sun above the horizon`<br>`has the sun risen yet` |
| 29 | Time until sunrise | `how long until sunrise`<br>`how much time until the sun comes up`<br>`how many hours until sunrise` |
| 30 | Time until sunset | `how long until sunset`<br>`how much time until the sun goes down`<br>`how many hours until sunset` |

### Calendar

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 31 | Today's agenda | `what's on my calendar today`<br>`read my agenda for today`<br>`what do I have scheduled today` |
| 32 | Tomorrow's agenda | `what's on my calendar tomorrow`<br>`read my agenda for tomorrow`<br>`what do I have scheduled tomorrow` |
| 33 | Next seven days | `what's on my calendar for the next seven days`<br>`read my agenda for the next seven days`<br>`what do I have scheduled over the next week` |
| 34 | Weekend agenda | `what's on my calendar this weekend`<br>`read my weekend agenda`<br>`what do I have scheduled this weekend` |
| 35 | Next upcoming event | `what's my next calendar event`<br>`what do I have coming up next`<br>`when is my next appointment` |
| 36 | First event tomorrow | `what's my first event tomorrow`<br>`when does my first appointment start tomorrow`<br>`tell me my first calendar event tomorrow` |
| 37 | Number of events today | `how many events do I have today`<br>`count my calendar events today`<br>`how full is my calendar today` |
| 38 | Whether tomorrow has events | `do I have anything scheduled tomorrow`<br>`is my calendar empty tomorrow`<br>`do I have any events tomorrow` |
| 39 | Number of events in the next seven days | `how many events do I have in the next seven days`<br>`count my calendar events for the next week`<br>`how many appointments do I have over the next seven days` |
| 40 | Events happening now | `am I in a calendar event now`<br>`what's happening on my calendar right now`<br>`is anything scheduled right now` |
| 41 | Today's all-day events | `what all day events do I have today`<br>`read today's all day events`<br>`do I have anything that lasts all day on my calendar today` |

### Spelling

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 42 | Spell a word or name | `spell accommodate`<br>`how do you spell accommodate`<br>`what is the spelling of accommodate` |
| 43 | Spell using the NATO alphabet | `use the NATO alphabet to spell coffee`<br>`in the NATO alphabet how do you spell coffee`<br>`NATO spell coffee` |
| 44 | Count the letters in a word | `how many letters are in Mississippi`<br>`count the letters in Mississippi`<br>`what is the letter count of Mississippi` |

### Dictionary

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 45 | Define a word | `define serendipity`<br>`what does serendipity mean`<br>`give me the definition of serendipity` |
| 46 | Find a word's parts of speech | `what part of speech is resilient`<br>`give me the parts of speech for resilient`<br>`how is resilient classified in the dictionary` |
| 47 | Find synonyms | `what are synonyms for resilient`<br>`give me a synonym for resilient`<br>`what is another word for resilient` |
| 48 | Find antonyms | `what are antonyms for resilient`<br>`give me an antonym for resilient`<br>`what is the opposite of resilient` |
| 49 | Hear a word in a sentence | `use hello in a sentence`<br>`give me an example sentence for hello`<br>`give me an example of how to use hello` |

### Wikipedia

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 50 | Read a Wikipedia introduction | `look up aurora borealis on Wikipedia`<br>`Wikipedia summary for aurora borealis`<br>`what does Wikipedia say about aurora borealis` |
| 51 | Identify the best matching Wikipedia article | `find the Wikipedia article title for aurora borealis`<br>`which Wikipedia article matches aurora borealis`<br>`what is the Wikipedia article called for aurora borealis` |
| 52 | Get the Wikipedia article link | `give me the Wikipedia link for aurora borealis`<br>`what's the Wikipedia URL for aurora borealis`<br>`get the Wikipedia article link for aurora borealis` |

### Date and time

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 53 | Tomorrow's date | `what date is it tomorrow`<br>`what day is it tomorrow`<br>`tell me tomorrow's date` |
| 54 | Yesterday's date | `what date was it yesterday`<br>`what day was it yesterday`<br>`tell me yesterday's date` |
| 55 | ISO week number | `what week number is it`<br>`what is the current ISO week`<br>`what week of the year is it` |
| 56 | Days left after today in this month | `how many days are left in this month`<br>`how many days until the end of the month`<br>`how many more days are in this month` |
| 57 | Time until midnight | `how long until midnight`<br>`how many hours until midnight`<br>`how much time is left before midnight` |
| 58 | Day number within the year | `what day number of the year is it`<br>`what is today's day of the year`<br>`how many days into the year are we` |

### Shopping list

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 59 | Read unchecked shopping items | `what's on my shopping list`<br>`read my shopping list`<br>`tell me what I still need to buy` |
| 60 | Count unchecked shopping items | `how many items are on my shopping list`<br>`count my shopping list items`<br>`how many items do I still need to buy` |

## Built-in requests

### Clock and timers

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 61 | Current time | `what time is it`<br>`tell me the time`<br>`what is the current time` |
| 62 | Today's date | `what is the date`<br>`tell me the date`<br>`what is the date today` |
| 63 | Start a timer | `set a timer for five minutes`<br>`start a five minute timer`<br>`timer for five minutes` |
| 64 | Start a named timer | `set a timer for ten minutes called pasta`<br>`ten minute timer named pasta`<br>`set a timer named pasta for ten minutes` |
| 65 | Check time remaining | `how much time is left on the timer`<br>`how long is left on my timer`<br>`timer status` |
| 66 | Pause a timer | `pause my timer`<br>`pause the timer`<br>`pause timer` |
| 67 | Resume a timer | `resume my timer`<br>`resume the timer`<br>`resume timer` |
| 68 | Add time to a timer | `add two minutes to my timer`<br>`increase my timer by two minutes`<br>`add two minutes to the timer` |
| 69 | Subtract time from a timer | `remove one minute from the timer`<br>`decrease my timer by one minute`<br>`remove one minute from my timer` |
| 70 | Cancel one timer | `cancel my timer`<br>`cancel the timer`<br>`cancel timer` |
| 71 | Cancel all timers | `cancel all timers`<br>`stop all my timers`<br>`stop all of my timers` |
| 72 | Run a command after a delay | `turn off the kitchen lights in five minutes`<br>`in five minutes turn off the kitchen lights`<br>`in five minutes switch off the kitchen lights` |

### Lights, plugs, and room temperature

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 73 | Turn on room lights | `turn on the kitchen lights`<br>`kitchen lights on`<br>`light up the kitchen` |
| 74 | Turn off room lights | `turn off the kitchen lights`<br>`kitchen lights off`<br>`switch off the lights in the kitchen` |
| 75 | Dim room lights | `set the brightness of the kitchen to fifty percent`<br>`set kitchen brightness to fifty percent`<br>`set the brightness in the kitchen to fifty percent` |
| 76 | Change room light color | `set the lights in the kitchen to blue`<br>`make the kitchen blue`<br>`set the color of the kitchen to blue` |
| 77 | Turn on a named plug or switch | `turn on the coffee plug`<br>`coffee plug on`<br>`turn the coffee plug on` |
| 78 | Turn off a named plug or switch | `turn off the coffee plug`<br>`coffee plug off`<br>`switch the coffee plug off` |
| 79 | Check whether any room lights are on | `are any kitchen lights on`<br>`are there any lights on in the kitchen`<br>`are there any kitchen lights on` |
| 80 | Count the lights that are on in a room | `how many kitchen lights are on`<br>`how many lights are on in the kitchen`<br>`how many of the kitchen lights are on` |
| 81 | Find which lights are on in a room | `which kitchen lights are on`<br>`which lights are on in the kitchen`<br>`which of the kitchen lights are on` |
| 82 | Read a room's temperature | `what is the temperature in the living room`<br>`how warm is the living room`<br>`what is the living room temperature` |
| 83 | Set a room's thermostat | `set the bedroom temperature to 20 degrees`<br>`set the temperature in the bedroom to 20 degrees`<br>`set bedroom temp to 20` |

### Fans, covers, scenes, and cleaning

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 84 | Turn on a fan | `turn on the ceiling fan`<br>`ceiling fan on`<br>`switch the ceiling fan on` |
| 85 | Turn off a fan | `turn off the ceiling fan`<br>`ceiling fan off`<br>`switch the ceiling fan off` |
| 86 | Set fan speed | `set the ceiling fan speed to fifty percent`<br>`change the ceiling fan to fifty percent`<br>`set the speed of the ceiling fan to fifty percent` |
| 87 | Open curtains | `open the curtains in the living room`<br>`open the living room curtains`<br>`raise the living room curtains` |
| 88 | Close curtains | `close the curtains in the living room`<br>`close the living room curtains`<br>`lower the living room curtains` |
| 89 | Set curtains halfway | `set the living room curtains to fifty percent`<br>`open the curtains to fifty percent in the living room`<br>`set the curtain position in the living room to fifty percent` |
| 90 | Check whether the garage door is open | `is the garage door open`<br>`is my garage door open`<br>`is the garage door closed` |
| 91 | Activate a scene | `activate the movie night scene`<br>`turn movie night on`<br>`change to the movie night scene` |
| 92 | Run a script | `run the morning routine script`<br>`start morning routine script`<br>`turn morning routine script on` |
| 93 | Start the robot vacuum | `start rover`<br>`start the rover`<br>`start my rover` |
| 94 | Dock the robot vacuum | `return rover to base`<br>`return the rover to base`<br>`return my rover` |

### Media and shopping

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 95 | Pause living room playback | `pause the music in the living room`<br>`pause the living room media player`<br>`pause my show in the living room` |
| 96 | Resume living room playback | `resume the music in the living room`<br>`unpause the living room media player`<br>`resume my show in the living room` |
| 97 | Set living room volume | `set the living room volume to thirty percent`<br>`set the volume in the living room to thirty percent`<br>`change the living room volume to thirty percent` |
| 98 | Mute the television | `mute the TV`<br>`mute my TV`<br>`mute music on the TV` |
| 99 | Add an item to the shopping list | `add milk to my shopping list`<br>`put milk on the list`<br>`add milk to the shopping list` |
| 100 | Check off a shopping list item | `check off milk from my shopping list`<br>`complete milk on the shopping list`<br>`check milk off my list` |

## Added custom requests

### Evening and overnight forecasts

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 101 | This evening's forecast | `what is the weather this evening`<br>`give me the forecast for this evening`<br>`how will the weather be this evening` |
| 102 | Tonight's overnight forecast | `what is the overnight forecast`<br>`give me the weather for tonight`<br>`what is the weather like overnight` |
| 103 | Tomorrow morning's forecast | `what is the weather tomorrow morning`<br>`give me tomorrow morning's forecast`<br>`how will the weather be tomorrow morning` |
| 104 | Tomorrow afternoon's forecast | `what is the weather tomorrow afternoon`<br>`give me tomorrow afternoon's forecast`<br>`how will the weather be tomorrow afternoon` |
| 105 | Today's expected precipitation amount | `how much precipitation is forecast today`<br>`how much precipitation are we expecting today`<br>`what is today's precipitation total forecast` |
| 106 | Tomorrow's expected precipitation amount | `how much precipitation is forecast tomorrow`<br>`how much precipitation are we expecting tomorrow`<br>`what is tomorrow's precipitation total forecast` |
| 107 | Overnight freezing temperatures | `will it get below freezing tonight`<br>`will temperatures reach freezing overnight`<br>`is freezing weather expected tonight` |

### Sun position

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 108 | Both sunrise and sunset times | `what time are sunrise and sunset`<br>`tell me the next sunrise and sunset`<br>`when will the sun rise and set` |
| 109 | Sun elevation above or below the horizon | `how high is the sun`<br>`what is the sun's elevation`<br>`tell me the solar elevation` |
| 110 | Whether the sun is climbing or descending | `is the sun climbing or descending`<br>`is the sun currently rising or falling`<br>`which way is the sun's elevation changing` |

### More calendar requests

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 111 | Events starting later today | `what is left on my calendar today`<br>`what meetings are still coming up today`<br>`what events are starting later today` |
| 112 | This afternoon's agenda | `what's on my calendar this afternoon`<br>`read my agenda for this afternoon`<br>`what am I doing this afternoon` |
| 113 | This evening's agenda | `what's on my calendar this evening`<br>`read my agenda for this evening`<br>`what do I have scheduled tonight` |
| 114 | Next Monday through Friday's agenda | `what's on my calendar next workweek`<br>`read my calendar for next Monday through Friday`<br>`what do I have scheduled next workweek` |
| 115 | Location of the next event | `where is my next calendar event`<br>`where do I need to go for my next appointment`<br>`what is the location of my next event` |
| 116 | Time until the next event | `how long until my next calendar event`<br>`how much time before my next appointment`<br>`how soon is my next calendar event` |

### More date requests

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 117 | Date one week from today | `what date is a week from today`<br>`what is the date seven days from now`<br>`tell me the date one week from today` |
| 118 | Date of the next Monday | `what date is next Monday`<br>`when is the next Monday`<br>`tell me the date of the next Monday` |
| 119 | Date of the last day of this month | `what is the last day of this month`<br>`what date does this month end`<br>`when is the end of this month` |
| 120 | Days until the weekend | `how many days until the weekend`<br>`how long until the weekend starts`<br>`how many days to go before the weekend` |

### More dictionary requests

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 121 | Check whether a word is in the dictionary | `is bright in the dictionary`<br>`does the dictionary have bright`<br>`check if bright is in the dictionary` |
| 122 | Hear up to three meanings of a word | `what are the different meanings of bright`<br>`list the dictionary meanings of bright`<br>`give me several definitions of bright` |

### Home sensors

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 123 | Find open window sensors | `which window sensors are open`<br>`are any monitored windows open`<br>`check my window sensors` |
| 124 | Find open door and garage door sensors | `which door sensors are open`<br>`are any monitored doors open`<br>`check my door sensors` |
| 125 | Read water leak sensors | `are my leak sensors detecting water`<br>`which leak sensors report water`<br>`check my water leak sensors` |
| 126 | Read current motion sensors | `which motion sensors are active`<br>`are my motion sensors detecting movement`<br>`check the status of my motion sensors` |
| 127 | Find sensors or devices reporting low batteries | `which devices have low batteries`<br>`do any monitored devices need batteries`<br>`check for low batteries` |
| 128 | Find monitored sensors that stopped reporting | `which monitored sensors are unavailable`<br>`are any monitored sensors offline`<br>`check for unavailable sensors` |
| 129 | Read a monitored sensor by name | `read the sensor named Basement Humidity`<br>`tell me the reading from Basement Humidity`<br>`what does the sensor named Basement Humidity report` |
| 130 | Read humidity sensors assigned to a room | `what is the humidity in living room`<br>`how humid is it in living room`<br>`read the humidity sensors in living room` |

## To-do lists and home timer helpers

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 131 | Add a task | `add buy batteries to my to do list`<br>`put buy batteries on my task list`<br>`add a task called buy batteries` |
| 132 | Read open tasks | `what is on my to do list`<br>`read my task list`<br>`what tasks are still open` |
| 133 | Count open tasks | `how many tasks are on my to do list`<br>`count my open tasks`<br>`how many tasks do I have left` |
| 134 | Check off a task | `check off buy batteries on my to do list`<br>`complete the task buy batteries`<br>`mark buy batteries done on my task list` |
| 135 | Start a home timer in minutes | `start a home timer for five minutes`<br>`set a home timer for ten minutes`<br>`home timer for one minute` |
| 136 | Start a home timer in seconds | `start a home timer for thirty seconds`<br>`set a home timer for ten seconds`<br>`home timer for one second` |
| 137 | Start a home timer in hours | `start a home timer for two hours`<br>`set a home timer for one hour`<br>`home timer for three hours` |
| 138 | Check the home timer | `how much time is left on my home timer`<br>`what is the status of my home timer`<br>`home timer status` |
| 139 | Pause the home timer | `pause my home timer`<br>`pause the home timer`<br>`pause home timer` |
| 140 | Resume the home timer | `resume my home timer`<br>`resume the home timer`<br>`continue my home timer` |
| 141 | Cancel the home timer | `cancel my home timer`<br>`cancel the home timer`<br>`stop my home timer` |

## More everyday requests

### Rain and calendar planning

The rain request finds the first upcoming hourly forecast marked as rain or thunderstorms with rain. Calendar mornings run from midnight to noon, and afternoons run from noon to 6 p.m.

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 142 | Next rainy hour in the forecast | `when will it rain next`<br>`what time is it going to rain`<br>`when should I expect rain` |
| 143 | Calendar for this morning | `what's on my calendar this morning`<br>`what am I doing this morning`<br>`read my schedule for this morning` |
| 144 | Calendar for tomorrow morning | `what's on my calendar tomorrow morning`<br>`what am I doing tomorrow morning`<br>`read my schedule for tomorrow morning` |
| 145 | Calendar for tomorrow afternoon | `what's on my calendar tomorrow afternoon`<br>`what am I doing tomorrow afternoon`<br>`read my schedule for tomorrow afternoon` |
| 146 | Calendar for the day after tomorrow | `what's on my calendar the day after tomorrow`<br>`what am I doing the day after tomorrow`<br>`read my schedule for the day after tomorrow` |
| 147 | Last calendar event today | `what's my last event today`<br>`when is my last appointment today`<br>`what's last on my calendar today` |

### Shopping and task deadlines

List checks match the full name of an open item, ignoring capitalization. Deadline requests use each open task’s due date in your Home Assistant time zone. Tasks with a due time become overdue at that time. Tasks with only a date become overdue the following day.

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 148 | Check for an open item on the shopping list | `is milk on my shopping list`<br>`do I have milk on the shopping list`<br>`check my shopping list for milk` |
| 149 | Check for an open item on the to-do list | `is buy batteries on my to-do list`<br>`do I have buy batteries on the to-do list`<br>`check my to-do list for buy batteries` |
| 150 | Tasks due today | `what tasks are due today`<br>`what's due today`<br>`read my tasks due today` |
| 151 | Tasks due tomorrow | `what tasks are due tomorrow`<br>`what's due tomorrow`<br>`read my tasks due tomorrow` |
| 152 | Overdue tasks | `what tasks are overdue`<br>`what's past due`<br>`read my overdue tasks` |

### Dates and time calculations

Ask about 1 to 52 weeks ahead, 1 to 365 days ago, or 1 to 1,440 minutes from now.

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 153 | Date weeks from now | `what date is it in two weeks`<br>`what day is two weeks from today`<br>`date in two weeks` |
| 154 | Date a number of days ago | `what date was it ten days ago`<br>`what day was ten days ago`<br>`date ten days ago` |
| 155 | Clock time after a delay | `what time will it be in twenty minutes`<br>`what time is twenty minutes from now`<br>`time in twenty minutes` |
| 156 | Days until New Year's Day | `how many days until New Year's Day`<br>`how long until next year`<br>`days until the new year` |
| 157 | Number of days in this month | `how many days are in this month`<br>`how long is this month`<br>`how many days does this month have` |

### Cooking and unit conversions

Cooking conversions use US customary measurements. Use whole numbers from 1 to 1,000 for amounts and 0 to 600 for temperatures. For cups, you can also ask about a quarter, half, or three quarters of a cup in tablespoons.

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 158 | Fahrenheit to Celsius | `convert 350 degrees Fahrenheit to Celsius`<br>`what is 350 Fahrenheit in Celsius`<br>`350 Fahrenheit to Celsius` |
| 159 | Celsius to Fahrenheit | `convert 20 degrees Celsius to Fahrenheit`<br>`what is 20 Celsius in Fahrenheit`<br>`20 Celsius to Fahrenheit` |
| 160 | Cups to tablespoons | `how many tablespoons are in two cups`<br>`convert two cups to tablespoons`<br>`two cups in tablespoons` |
| 161 | Tablespoons to teaspoons | `how many teaspoons are in two tablespoons`<br>`convert two tablespoons to teaspoons`<br>`two tablespoons in teaspoons` |
| 162 | Cups to fluid ounces | `how many fluid ounces are in two cups`<br>`convert two cups to fluid ounces`<br>`two cups in fluid ounces` |
| 163 | Pounds to kilograms | `how many kilograms are in two pounds`<br>`convert two pounds to kilograms`<br>`two pounds in kilograms` |
| 164 | Miles to kilometers | `how many kilometers are in two miles`<br>`convert two miles to kilometers`<br>`two miles in kilometers` |
| 165 | A quarter cup in tablespoons | `how many tablespoons are in a quarter cup`<br>`convert a quarter cup to tablespoons`<br>`a quarter cup in tablespoons` |
| 166 | Half a cup in tablespoons | `how many tablespoons are in half a cup`<br>`convert half a cup to tablespoons`<br>`half a cup in tablespoons` |
| 167 | Three quarters of a cup in tablespoons | `how many tablespoons are in three quarters of a cup`<br>`convert three quarters of a cup to tablespoons`<br>`three quarters of a cup in tablespoons` |

### Quick decisions

| # | Request | Three ways to ask |
| ---: | --- | --- |
| 168 | Flip a coin | `flip a coin`<br>`heads or tails`<br>`toss a coin` |
| 169 | Roll one six-sided die | `roll a die`<br>`roll one die`<br>`roll a six sided die` |
