---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Joint
up: 927
---

# Ankle Joint

# Ankle Joint (Talocrural Joint)

### Type of Joint
* It is a Synovial joint of the **hinge variety**.
* It is the only example in the human body of a true **mortise joint**.

### Articular Surfaces
* **Proximal Articular Surface (Female Surface):** Formed by a deep tibiofibular socket (mortise). It is created by the lower articular end of the tibia, the medial malleolus of the tibia, the lateral malleolus of the fibula, and the inferior transverse tibiofibular ligament. The socket is wider anteriorly and narrower posteriorly.
* **Distal Articular Surface (Male Surface):** Formed by the saddle-shaped trochlear surface of the body of the [[Talus]]. The trochlear surface is convex anteroposteriorly and slightly concave transversely. It is also wider anteriorly and narrower posteriorly to perfectly complement the tibiofibular mortise.

### Ligaments of the Ankle Joint

| Ligament | Description and Attachments |
| :--- | :--- |
| **Fibrous Capsule** | Encircles the joint. It is thin and loose anteriorly and posteriorly to allow for hinge movements, but it is heavily reinforced on the sides by the collateral ligaments. |
| **Medial Collateral Ligament** | Also known as the [[Deltoid ligament]]. It is a massive, strong, triangular band attached to the apex and borders of the medial malleolus. It consists of superficial fibers (tibionavicular, tibiocalcaneal, and superficial posterior tibiotalar) and deep fibers (anterior tibiotalar and deep posterior tibiotalar). It acts to prevent excessive eversion. |
| **Lateral Collateral Ligament** | Weaker than the medial ligament and consists of three distinct bands:<br>1. **[[Anterior talofibular ligament]]**: Passes from the lateral malleolus to the neck of the talus.<br>2. **Posterior talofibular ligament**: Passes from the malleolar fossa of the fibula to the lateral tubercle of the talus.<br>3. **Calcaneofibular ligament**: A long, rounded cord that passes from the lateral malleolus to the lateral surface of the calcaneum. |

> [!warning] Diagram Alert
> coronal section of the ankle joint showing the articular mortise and collateral ligaments

### Relations of the Ankle Joint
* **Anteriorly (Medial to Lateral):**
  * Tibialis anterior
  * Extensor hallucis longus
  * Anterior tibial artery
  * Deep fibular (peroneal) nerve
  * Extensor digitorum longus
  * Peroneus (fibularis) tertius
  * *Mnemonic:* **T**all **H**imalayas **A**re **N**ever **D**ry **P**laces
* **Posteromedially (Medial to Lateral, grooving behind medial malleolus):**
  * Tibialis posterior
  * Flexor digitorum longus
  * Posterior tibial artery
  * [[Tibial nerve]]
  * Flexor hallucis longus
  * *Mnemonic:* **T**alented **D**octors **A**re **N**ever **H**ungry
* **Posterolaterally (behind the lateral malleolus):**
  * Peroneus brevis (anterior)
  * Peroneus longus (posterior)

### Blood and Nerve Supply
* **Blood Supply:** Derived from the malleolar branches of the anterior tibial, posterior tibial, and fibular arteries.
* **Nerve Supply:** Derived from articular branches of the deep fibular, tibial, saphenous, and sural nerves.

### Movements and Muscles
As a hinge joint, active movements are strictly limited to one plane (sagittal plane).

| Movement | Biomechanics and Joint Stability | Principal Muscles | Accessory Muscles |
| :--- | :--- | :--- | :--- |
| **Dorsiflexion** | The forefoot is raised. This represents the **close-pack position** (maximum congruence). The wider anterior trochlea of the talus wedges tightly into the narrower posterior part of the tibiofibular mortise, making the joint highly stable. | Tibialis anterior | Extensor digitorum longus, Extensor hallucis longus, Peroneus tertius |
| **Plantar flexion** | The foot points downwards. The joint is relatively unstable in this position because the narrow posterior part of the talus sits loosely in the wider anterior part of the mortise. | Gastrocnemius, Soleus | Plantaris, Tibialis posterior, Flexor hallucis longus, Flexor digitorum longus |

### Clinical Anatomy
* **Ankle Sprains:** The vast majority of ankle sprains are **inversion sprains**, which tear the weaker lateral collateral ligaments. The anterior talofibular ligament is the most frequently injured. Eversion sprains (tearing the deltoid ligament) are extremely rare due to the ligament's immense strength; typically, severe eversion forces will avulse the medial malleolus before the ligament tears.
* **High Heels Impact:** Wearing high heels forces the ankle joint into chronic plantar flexion. Since this is a loose-packed, unstable position, individuals wearing high heels are highly susceptible to twisting the ankle and suffering lateral ligament sprains.
* **True Sprains vs. Dislocations:** True sprains of the ankle joint itself are caused by forced plantar flexion, tearing the anterior fibers of the capsule. Pure dislocations of the ankle are rare due to the deep, bony mortise socket. When dislocations occur, they are nearly always accompanied by fractures of one or both malleoli (e.g., Pott's fracture).
* **Joint Aspiration/Injection:** When required, a needle is safely introduced anteriorly between the tendons of the extensor hallucis longus and the tibialis anterior while the foot is partially plantar-flexed.
* **Ankylosis Prevention:** The optimal position to immobilize the ankle joint to prevent functional ankylosis is in slight plantar flexion.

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
