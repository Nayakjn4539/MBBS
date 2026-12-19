---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Circulation
up: 852
---

# Perforators of Leg

### Anatomy of the Perforators of the Leg

Perforating veins (perforators) are crucial communicating vascular channels in the lower limb that pierce the deep fascia to connect the superficial venous system to the deep venous system. Unidirectional blood flow (from superficial to deep) is strictly maintained by the presence of valves within these perforating veins. 

#### Classification and Location of Perforators

The perforators of the leg are primarily divided into lateral and medial groups based on their anatomical position and the specific venous systems they connect.

**1. Lateral Perforator**
*   **Location:** Situated at the junction of the middle and lower thirds of the leg.
*   **Connections:** It connects the small saphenous vein (or one of its tributaries) with the deep peroneal vein.

**2. Medial Perforators**
There are three constant medial perforators that systematically connect the superficial posterior arch vein with the deep posterior tibial vein. 
*   **Upper medial perforator:** Located at the junction of the middle and lower thirds of the leg.
*   **Middle medial perforator:** Located just above the medial malleolus.
*   **Lower medial perforator:** Located posteroinferior to the medial malleolus.

| Perforator Group | Specific Perforator | Level in the Leg | Superficial Vein | Deep Vein |
| :--- | :--- | :--- | :--- | :--- |
| **Lateral** | Lateral perforator | Junction of middle & lower 1/3 | Small saphenous vein | Peroneal vein |
| **Medial** | Upper medial | Junction of middle & lower 1/3 | Posterior arch vein | Posterior tibial vein |
| **Medial** | Middle medial | Above the medial malleolus | Posterior arch vein | Posterior tibial vein |
| **Medial** | Lower medial | Posteroinferior to medial malleolus | Posterior arch vein | Posterior tibial vein |

*Mnemonic for the Medial Perforators' Connections:* 
**P**ost **A**rch **P**asses **T**hrough to **P**osterior **T**ibial. 
*(**P**osterior **A**rch vein connects to **P**osterior **T**ibial vein)*

> [!warning] Diagram Alert
> anatomical locations of the upper, middle, and lower medial perforators and the lateral perforator in the leg showing their superficial to deep venous connections

#### Clinical Anatomy and Applied Aspects

**1. Pathogenesis of Varicose Veins**
If the valves within the perforating veins become incompetent, the physiological unidirectional flow is disrupted. Venous blood flows backwards from the high-pressure deep veins into the low-pressure superficial veins. This abnormal pressure gradient causes pathological distension of the superficial veins, leading to [[varicose veins]] and subsequent venous ulcers. 

**2. Deep Vein Thrombosis (DVT) Sequelae**
Following an episode of deep vein thrombosis that affects the perforating veins, these vessels often recanalize without functioning valves, leading to chronic venous insufficiency and varicosities.

**3. Clinical Testing of Perforators**
*   **Tourniquet Test / Perforator Competency:** To test the competency of the perforating veins, pressure is maintained at the saphenofemoral junction for about a minute. If there is a gradual filling of the varices below the occlusion, it strongly indicates incompetency of the perforating veins, as blood is abnormally passing from the deep to the superficial veins.
*   **Perthe's Test:** This test evaluates the patency of deep veins. A tourniquet is tied around the upper part of the thigh (tight enough to prevent superficial reflux) and the patient is asked to walk briskly. 
    *   *Normal Deep/Perforating Veins:* The action of the calf muscle pump will cause the varicose veins to shrink.
    *   *Blocked Deep/Perforating Veins:* The varicose veins will become increasingly distended and prominent.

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
