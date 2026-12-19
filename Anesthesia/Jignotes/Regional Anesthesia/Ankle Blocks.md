---
status: pending
tags: []
subject: Anesthesia
topic: Regional Anesthesia
up: 163
---

# Ankle Blocks

# Ankle Block in Regional Anesthesia

An ankle block is a highly effective, low-technology, and fast method to provide complete surgical anesthesia to the foot and toes. It involves blocking the five terminal nerves that supply sensation to the foot. Because it relies entirely on local anatomy and superficial landmarks, it does not strictly require an ultrasound, though ultrasound can be used for precision. 

## Key Principles & Precautions
* **Patient Comfort:** Ankle blocks require up to five separate needle punctures. This can be significantly uncomfortable, making **adequate sedation and analgesia premedication** essential before starting the procedure.
* **Avoid Ischemia:** You must **strictly avoid vasoconstrictors (like Epinephrine)** in your local anesthetic mixture. The foot and toes are supplied by end-arteries, and vasoconstriction can lead to severe ischemic complications, including tissue necrosis and gangrene.
* **Volume Control:** Limit the volume of local anesthetic injected at each site (typically 3 to 5 mL per nerve) to prevent excessive tissue tension, which can act as a physiological tourniquet and further compromise blood flow.
* **Systemic Toxicity:** Although the foot does not have a massive blood supply (meaning rapid systemic absorption is rare), the cumulative volume required to block five distinct nerves still puts the patient at risk for Local Anesthetic Systemic Toxicity (LAST). Always adhere to safe dosing limits.

## Anatomy of the Five Nerves

**Mnemonic to remember the 5 nerves:**
**S**tudents **D**rop **S**ome **T**ough **S**ubjects
* **S**aphenous
* **D**eep Peroneal
* **S**uperficial Peroneal
* **T**ibial
* **S**ural

*Fun Fact/Mnemonic for Origins:* **The Saphenous is the Femoral Rebel.** 
Four out of the five nerves supplying the foot are terminal branches of the **Sciatic Nerve**. The only exception is the **Saphenous Nerve**, which is the terminal sensory branch of the **Femoral Nerve**. 

### Comprehensive Breakdown of the 5 Nerves

| Nerve | Origin | Sensory Innervation | Landmarks & Technique |
|-------|--------|---------------------|-----------------------|
| **Saphenous Nerve** | Femoral Nerve | <ul><li>Anteromedial aspect of the foot</li><li>Medial ankle joint</li></ul> | <ul><li>**Landmark:** Anterior to the medial malleolus, near the great saphenous vein.</li><li>**Technique:** Infiltrate 5 mL of local anesthetic in a subcutaneous wheal running medially.</li></ul> |
| **Deep Peroneal Nerve** | Common Peroneal (Sciatic) | <ul><li>**1st dorsal web space** (between the big toe and second toe)</li><li>Motor supply to toe extensors</li></ul> | <ul><li>**Landmark:** Anterior ankle, directly between the Extensor Hallucis Longus (EHL) and Extensor Digitorum Longus (EDL) tendons, lateral to the dorsalis pedis artery.</li><li>**Technique:** Insert needle perpendicular to the skin lateral to the pulse until bone is contacted. Inject 5 mL while slowly withdrawing.</li></ul> |
| **Superficial Peroneal Nerve** | Common Peroneal (Sciatic) | <ul><li>Dorsum (top) of the foot</li><li>All toes (EXCEPT the 1st web space)</li></ul> | <ul><li>**Landmark:** Superficial to the extensor retinaculum on the anterior leg.</li><li>**Technique:** Create a subcutaneous ridge/wheal of 5 mL local anesthetic spanning between the medial and lateral malleoli over the anterior foot.</li></ul> |
| **Tibial Nerve** | Sciatic Nerve | <ul><li>The **sole** of the foot (medial and lateral plantar)</li><li>The heel (calcaneal branch)</li><li>Tips of the toes</li></ul> | <ul><li>**Landmark:** Posterior to the medial malleolus, just behind the posterior tibial artery pulse.</li><li>**Technique:** Insert needle just posterior to the artery pulse. Inject 5 mL in the anatomical pocket deep to the flexor retinaculum.</li></ul> |
| **Sural Nerve** | Tibial Nerve (Sciatic) | <ul><li>Lateral aspect of the foot</li></ul> | <ul><li>**Landmark:** Groove between the lateral malleolus and the Achilles tendon, near the small saphenous vein.</li><li>**Technique:** Inject 5 mL of local anesthetic subcutaneously in this groove.</li></ul> |

## The Streamlined "3-in-1 Stick" Technique

Performing an ankle block traditionally means five painful needle sticks. To maximize patient comfort, you can anesthetize the entire anterior aspect of the foot with a single entry point:

1. **The Anterior Entry (Deep Peroneal):** Identify the groove between the EHL and EDL tendons. Insert your needle straight down to the bone. Inject the local anesthetic for the Deep Peroneal nerve as you withdraw.
2. **The Lateral Redirection (Superficial Peroneal):** Before pulling the needle completely out of the skin, redirect it laterally and almost parallel to the skin. Advance and inject a subcutaneous band of local anesthetic toward the lateral malleolus.
3. **The Medial Redirection (Saphenous):** Pull the needle back just under the skin again, redirect it medially, and inject a subcutaneous band toward the medial malleolus.
4. **The Posterior Sticks:** You will still need separate skin punctures for the **Tibial Nerve** (behind the medial malleolus) and the **Sural Nerve** (behind the lateral malleolus). 

*Note: You do not always have to block all five nerves. Tailor the block to the specific surgical field. If the surgeon is only operating on the lateral foot, you may only need to block the Sural and Superficial Peroneal nerves.*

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
