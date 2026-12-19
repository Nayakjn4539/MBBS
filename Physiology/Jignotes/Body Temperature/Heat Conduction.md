---
status: pending
tags: []
subject: Physiology
topic: Body Temperature
up: 785
---

# Heat Conduction

Heat conduction is the fundamental mechanism of heat exchange between objects or substances at different temperatures that are in **direct physical contact** with one another. Along with radiation, convection, and evaporation, it serves as a primary method for regulating body temperature and dissipating metabolic heat.

### Mechanism of Action
*   **Kinetic Energy Transfer:** All matter possesses molecular motion, which is proportional to its temperature. During conduction, the rapidly moving molecules of a warmer object (e.g., the human body) collide with the slower-moving molecules of a cooler object, transferring thermal energy.
*   **Thermal Gradient:** The exact amount of heat transferred between the body and the external environment is strictly proportional to the temperature difference between the two contacting surfaces. Heat invariably flows down the gradient from the warmer surface to the cooler surface.

### Proportions of Conductive Heat Loss
Under normal resting conditions in a temperate environment, heat loss via conduction is divided into two main categories:
*   **Conduction to Solid Objects:** Direct heat loss from the body surface to solid objects (such as a bed, a chair, or the floor) accounts for only a minute quantity—about **3%**—of total body heat loss.
*   **Conduction to Air:** Direct heat transfer to the ambient air surrounding the body represents a much more sizable proportion of total heat loss, approximately **15%**. 

### The Interplay of Conduction and Convection
Conduction to a fluid or gas is highly dependent on and aided by **convection** (the bulk movement of molecules away from the area of contact). 
*   When the skin conducts heat to the adjacent layer of air, the air warms up and its specific gravity decreases. 
*   Because warm air is less dense, it naturally rises and is immediately replaced by falling cooler air. 
*   This continuous convective airflow ensures that a new supply of unheated air is constantly brought into contact with the skin, maintaining a steep thermal gradient and allowing conductive heat loss to continue uninterrupted.

### Clinical and Physiological Applications
*   **Thermoregulatory Defenses:** In cold environments, the body minimizes conductive heat loss via **[[cutaneous vasoconstriction]]**. By shunting warm blood away from the skin surface and into the deep core, the skin temperature drops, thereby minimizing the thermal gradient between the skin and the cold environment.
*   **Treatment of [[Heatstroke]]:** In extreme hyperthermia, placing a patient in a cold-water bath is a highly effective, life-saving intervention. Because water absorbs and conducts heat away from the body much more rapidly and efficiently than air does, it causes a rapid reduction in core body temperature. 

> [!warning] Diagram Alert
> Flowchart demonstrating the transfer of kinetic energy from the skin surface to a solid object and to the surrounding air, highlighting the interplay between conduction and convection

### Mnemonic
To easily remember the four major mechanisms of heat loss from the body, remember **C**ool **C**ore **R**equires **E**nergy:
*   **C**onduction (direct contact)
*   **C**onvection (air/fluid movement)
*   **R**adiation (infrared electromagnetic waves)
*   **E**vaporation (sweat converting to vapor)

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
