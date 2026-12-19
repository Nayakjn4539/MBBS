---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Nerve
up: 874
---

# Sural Nerve

The sural nerve is a major, exclusively sensory peripheral nerve of the lower limb that provides cutaneous innervation to the posterior leg and lateral foot. 

#### Origin and Formation
*   **Main Origin:** It originates as a cutaneous branch of the [[tibial nerve]] within the middle of the popliteal fossa.
*   **Contributions:** As it descends, it is frequently joined by the sural communicating nerve, which is a branch of the common peroneal (fibular) nerve. 

#### Course and Relations
*   **In the Leg:** From the popliteal fossa, the sural nerve runs vertically downwards. Initially deep, it pierces the deep fascia in the middle of the posterior aspect (back) of the leg to become superficial.
*   **Companion Vessel:** Throughout its superficial course, the nerve closely accompanies the small saphenous vein (also known as the short saphenous vein).
*   **At the Ankle:** It passes superficially in the anatomical groove located between the lateral malleolus of the fibula and the tendocalcaneus (Achilles tendon). 
*   **In the Foot:** After passing behind the lateral malleolus, it continues forward along the lateral border of the foot.

#### Area of Distribution
The sural nerve is entirely sensory and provides cutaneous innervation to the following regions:
1.  The skin of the lower half of the back of the leg.
2.  The skin over the lateral aspect of the ankle.
3.  The entire lateral border of the foot, extending distally all the way to the tip of the little (fifth) toe.

> [!warning] Diagram Alert
> A posterior and lateral view of the lower limb showing the origin of the sural nerve in the popliteal fossa, its descent alongside the small saphenous vein, its passage behind the lateral malleolus, and its sensory distribution area on the lateral foot.

#### Clinical Anatomy
*   **Autologous Nerve Grafting:** The sural nerve is highly preferred by surgeons as an autologous peripheral nerve graft for repairing major nerve defects elsewhere in the body. It is ideal for grafting because it is exclusively cutaneous (resulting in no motor loss when harvested), superficial, and easily identified via its anatomical position between the tendocalcaneus and the lateral malleolus.
*   **Neuroma Formation:** The nerve has a notorious tendency to form a highly painful neuroma if it is transected or traumatized. This is a known complication following surgical repair of a ruptured calcaneal tendon or during placement of lateral ankle incisions. 

**Mnemonic to remember the Sural Nerve characteristics:**
**S**ural nerve travels with the **S**mall saphenous vein, provides **S**ensory supply to the **S**ide of the foot, and is a **S**uperior choice for **S**urgery (grafting).

#### Summary Table: Sural Nerve

| Feature | Anatomical Description |
| :--- | :--- |
| **Parent Nerve** | Tibial nerve (with communicating branch from common peroneal) |
| **Nerve Type** | Exclusively sensory (cutaneous) |
|| **Accompanying Vessel** | Small saphenous vein |
| **Key Bony Landmark** | Passes posterior to the lateral malleolus |
| **Sensory Territory** | Lower posterior leg, lateral ankle, lateral foot, and 5th toe |
| **Clinical Significance** | Premier choice for nerve grafting; prone to painful neuromas if injured |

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
