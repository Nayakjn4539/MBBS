---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Circulation
up: 848
---

# Fibular Artery

### Fibular Artery (Peroneal Artery)

**Overview and Origin**
* The fibular artery, also classically referred to as the peroneal artery, is the largest branch of the [[posterior tibial artery]].
* It typically originates in the posterior compartment of the leg, approximately 2.5 cm distal to the lower border of the popliteus muscle.
* The caliber of the fibular artery is often inversely related to the size of the anterior and posterior tibial arteries. 

**Course and Relations**
* Upon originating, the artery courses obliquely towards the [[fibula]].
* It descends vertically along the medial crest of the fibula, where it is intimately accompanied by the nerve to the flexor hallucis longus.
* It travels deeply in the posterior compartment, passing posterior to the inferior tibiofibular joint and the ankle joint.
* In its distal descent, it lies medial to the peroneal (fibularis) tendons.
* The artery terminates at the ankle/heel region by dividing into a number of lateral calcaneal branches.

**Branches and Distribution**
The fibular artery is the primary vascular supply for the lateral compartment and makes significant contributions to the posterior compartment. Its branches include:
1. **Muscular branches:** Supply the muscles of the posterior compartment. Select branches perforate the intermuscular septum to enter and supply the lateral compartment of the leg.
2. **Nutrient artery:** Enters the nutrient foramen of the fibula to provide the primary blood supply to the bone shaft.
3. **Communicating branch:** Connects transversely with a corresponding communicating branch from the posterior tibial artery, approximately 5 cm proximal to the lower end of the tibia.
4. **Perforating branch:** A large branch that pierces the interosseous membrane approximately 4 cm proximal to the ankle joint. It enters the anterior compartment to assist the vascular supply of the anterior leg and dorsum of the foot. Clinically, it may reinforce or completely replace the [[dorsalis pedis artery]] if the anterior tibial artery is diminutive.
5. **Lateral malleolar branches:** Pass to the lateral malleolus to participate in the lateral malleolar anastomotic network supplying the skin and joint.
6. **Calcaneal branches:** Terminal branches that supply the lateral aspect of the heel. They anastomose with lateral malleolar branches and the calcaneal branches of the posterior tibial artery.

> [!warning] Diagram Alert
> course of the fibular artery and its branches in the posterior and lateral compartments of the leg

**Anatomical Variations**
* While it normally branches from the posterior tibial artery, the fibular artery can rarely originate from the anterior tibial artery. This variation is almost always associated with an abnormally high bifurcation of the popliteal artery. 

**Mnemonic**
To easily remember the major branches of the Fibular (Peroneal) Artery, use the mnemonic:
**M**y **N**ew **C**at **P**lays **L**ocally
* **M**uscular branches
* **N**utrient artery to the fibula
* **C**ommunicating branch
* **P**erforating branch
* **L**ateral malleolar / calcaneal branches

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
