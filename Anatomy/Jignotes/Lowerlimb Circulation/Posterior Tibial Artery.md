---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Circulation
up: 847
---

# Posterior Tibial Artery

### Origin and Course

The **posterior tibial artery** is the larger terminal branch of the [[popliteal artery]]. It acts as the primary blood supply for the posterior compartment of the leg and the sole of the foot. 

*   **Beginning:** It begins at the distal border of the popliteus muscle, situated between the tibia and the fibula, deep to the gastrocnemius muscle. 
*   **Course in the Leg:** It enters the back of the leg by passing deep to the tendinous arch of the soleus muscle. As it descends, it courses downwards and slightly medially alongside the [[tibial nerve]] and is accompanied by its venae comitantes.
*   **Course at the Ankle:** It reaches the posteromedial side of the ankle, passing midway between the medial malleolus and the medial tubercle of the calcaneum. 
*   **Termination:** The artery ends deep to the [[flexor retinaculum]] by dividing into its two terminal branches: the medial and lateral plantar arteries.

> [!warning] Diagram Alert
> Flowchart tracing the origin of the posterior tibial artery from the popliteal artery down to its bifurcation into the medial and lateral plantar arteries at the ankle

### Relations at the Ankle (The Tarsal Tunnel)

As the posterior tibial artery passes behind the medial malleolus, it lies deep to the flexor retinaculum within the tarsal tunnel. The structures here are arranged in a highly specific anatomical order from anterior (medial) to posterior (lateral):

1.  Tendon of **T**ibialis posterior
2.  Tendon of flexor **D**igitorum longus
3.  Posterior tibial **A**rtery 
4.  Tibial **N**erve
5.  Tendon of flexor **H**allucis longus

### Branches of the Posterior Tibial Artery

The posterior tibial artery gives off numerous branches to supply the bones, muscles, and joints of the leg and foot.

| Branch Name | Description and Distribution |
| :--- | :--- |
| **Fibular (Peroneal) artery** | The largest branch of the posterior tibial artery, given off about 2.5 cm below the popliteus. It descends along the medial crest of the fibula to supply the posterior and lateral compartments of the leg. |
| **Nutrient artery to the tibia** | A large artery that pierces the nutrient foramen of the tibia to supply the bone. |
| **Muscular branches** | Multiple branches supplying the deep and superficial muscles of the posterior compartment of the leg (e.g., soleus, gastrocnemius, deep flexors). |
| **Circumflex fibular branch** | Winds around the lateral side of the neck of the fibula to join the arterial anastomoses around the knee joint. |
| **Communicating branch** | Runs transversely across the lower tibia (about 5 cm above the ankle) deep to the flexor hallucis longus, anastomosing with a similar branch from the fibular artery. |
| **Medial malleolar branches** | Pass around the medial malleolus to join the medial malleolar arterial network, supplying the overlying skin and tissues. |
| **Calcaneal branches** | Arise just before the terminal bifurcation, piercing the flexor retinaculum to supply the fat, skin of the heel, and the medial side of the sole. |
| **Terminal branches** | The **medial plantar artery** and **lateral plantar artery**, which supply the muscles, joints, and skin of the sole of the foot. |

### Clinical Anatomy

*   **Palpation of the Posterior Tibial Pulse:** The pulse of the posterior tibial artery can be easily palpated midway between the medial malleolus and the prominence of the heel (calcaneus), just behind the medial malleolus. This is a crucial clinical examination step for evaluating peripheral arterial diseases or conditions like *intermittent claudication*. 
*   **Tarsal Tunnel Syndrome:** The artery, along with the tibial nerve, runs in the confined space deep to the flexor retinaculum. Any swelling, inflammation of synovial sheaths, or anatomical abnormalities in this tunnel can compress the tibial nerve and associated vessels, leading to pain and numbness in the sole of the foot.

### Funny & Easy to Remember Mnemonics

To remember the order of structures passing behind the medial malleolus, deep to the flexor retinaculum (from anterior to posterior):
**"Talented Doctors Are Never Hungry"**
*   **T**alented: **T**ibialis posterior tendon
*   **D**octors: Flexor **D**igitorum longus tendon
*   **A**re: Posterior tibial **A**rtery
*   **N**ever: Tibial **N**erve
*   **H**ungry: Flexor **H**allucis longus tendon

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
