---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 486
---

### **Indices of Thermal Comfort**

Thermal comfort is a complex subjective sensation that depends on physical, physiological, and psychological factors. Over the years, several indices have been developed to evaluate whether an environment is comfortable and to assess heat stress, evolving from simple single-parameter measurements to complex multifactorial scales. 

Here are the six major indices of thermal comfort:

**1. Air Temperature**
*   This index only measures the dry bulb temperature.
*   *Limitation:* It is completely inadequate as an independent index because it ignores humidity, air velocity, and radiant heat.

**2. Air Temperature and Humidity**
*   Considers both dry bulb temperature and relative humidity.
*   *Limitation:* While better than air temperature alone, it is still an unsatisfactory index because it completely ignores air movement and radiation.

**3. Cooling Power**
*   Combines the effects of **temperature, humidity, and air movement**.
*   Measured using a device called the **Kata Thermometer**. 
*   *Historical Standard:* A **Dry Kata reading of ≥ 6** and a **Wet Kata reading of ≥ 20** were once regarded as indices of thermal comfort.
*   *Limitation:* Further research has shown that Kata cooling powers are not reliable indices of comfort conditions for the human body.

**4. Effective Temperature (ET)**
*   An arbitrary index that combines the effect of **temperature, humidity, and movement of internal air** on the human sensation of warmth or cold into a single value.
*   *Concept:* If an environment has an ET value of 30°C, it means the subjective sensation of warmth is exactly the same as being in a saturated, still-air atmosphere of 30°C. 
*   Obtained from special nomograms/charts (evolved by Houghton and Yaglou).
*   *Limitation:* Its major drawback is that it completely ignores the effect of **radiant heat** from surrounding structures.

**5. Corrected Effective Temperature (CET)**
*   A major improvement over the Effective Temperature index.
*   It incorporates all four physical factors of the environment: **Air temperature, Humidity, Air velocity, and Mean Radiant Heat**.
*   *Method:* To allow for radiant heat, the reading of the **Globe Thermometer** is substituted in place of the standard dry bulb temperature.
*   *Current Status:* CET and ET are currently the most widely used indices for assessing thermal comfort.

**6. McArdle’s Maximum Allowable Sweat Rate**
*   Evaluates thermal stress by looking at the physiological response (sweating) to an environment.
*   *Concept:* A sweat rate of **4.5 liters in 4 hours** is established as the maximum allowable sweat rate compatible with the physiological reactions of healthy, acclimatized young men exposed to repeated heat.
*   *Comfort Limit:* The Predicted Four-Hour Sweat Rate (**P4SR**) can be obtained from any combination of dry/wet bulb temperature, radiant heat, and air velocity under different work intensities. A **P4SR value of 3 liters** is considered the upper limit of the comfort zone.

---

### **Summary Table: Evolution of Thermal Comfort Indices**

| **Index** | **Temperature** | **Humidity** | **Air Movement** | **Radiant Heat** |
| :--- | :---: | :---: | :---: | :---: |
| **Air Temperature** | ✔ | ✖ | ✖ | ✖ |
| **Air Temp & Humidity** | ✔ | ✔ | ✖ | ✖ |
| **Cooling Power** | ✔ | ✔ | ✔ | ✖ |
| **Effective Temperature (ET)** | ✔ | ✔ | ✔ | ✖ |
| **Corrected Effective Temp (CET)** | ✔ | ✔ | ✔ | ✔ |
| **McArdle's (P4SR)** | ✔ | ✔ | ✔ | ✔ (Plus work intensity) |

> [!warning] Diagram Alert
> A progressive flowchart showing the evolution of thermal indices from basic Air Temperature to complex P4SR, highlighting the sequential addition of variables like humidity, air velocity, and radiant heat at each step

---

### **Mnemonic to Remember the 6 Indices**

> 🧠 **<u>A</u>**lways **<u>A</u>**void **<u>C</u>**atching **<u>E</u>**very **<u>C</u>**razy **<u>M</u>**onkey!

*   **A**lways = **A**ir Temperature
*   **A**void = **A**ir Temperature + Humidity
*   **C**atching = **C**ooling Power (Kata Thermometer)
*   **E**very = **E**ffective Temperature (ET)
*   **C**razy = **C**orrected Effective Temperature (CET)
*   **M**onkey = **M**cArdle's Max Allowable Sweat Rate (P4SR)

---

### **Clinical and Public Health Relevance**

*   **Occupational Health:** For gainful work involving sustained effort, maintaining a reasonable temperature is mandatory. Extreme deviation from comfort zones causes occupational hazards like **heat syncope, heat cramps, heat exhaustion, and fatal heat stroke** (hyperpyrexia > 106°F).
*   **Indian Factories Act Guidelines:** While the Indian Factories Act does not explicitly lay down a specific single temperature standard, Indian studies indicate that a **Corrected Effective Temperature (CET) of 20°C to 27°C (69°F to 80°F)** is the ideal comfort zone for workers in this country. Values beyond 28°C CET are considered hot and uncomfortable, and above 30°C CET becomes intolerably hot.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
