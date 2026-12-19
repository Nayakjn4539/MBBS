---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 901
---

# Extensor Digitorum Longus

### Extensor Digitorum Longus Muscle

The **Extensor digitorum longus** is a pennate muscle situated in the Anterior compartment of leg. It is a vital muscle for extending the toes and actively participates in dorsiflexion of the foot. 

> [!warning] Diagram Alert
> course of the extensor digitorum longus muscle from the fibula to the lateral four toes showing the dorsal digital expansions

#### Origin, Insertion, Nerve Supply, and Action

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Arises from the lateral condyle of the tibia, the upper one-fourth and anterior half of the middle two-fourths of the medial surface of the fibular shaft, and the adjacent upper part of the interosseous membrane. |
| **Insertion** | Divides into four distinct tendons for the lateral four toes. These tendons form the [[Dorsal digital expansion]] and insert into the bases of the middle and distal phalanges of the second to fifth toes. |
| **Nerve Supply** | [[Deep peroneal nerve]] (also known as the deep fibular nerve) with root values L5 and S1. |
| **Action** | Extends the lateral four toes at the metatarsophalangeal, proximal interphalangeal, and distal interphalangeal joints. It also acts as a dorsiflexor of the foot at the ankle joint. |

#### Course and Anatomical Relations

*   **Tendon Course:** The muscle fibers run distally to form a tendon that passes deep to the superior [[Extensor retinaculum]]. Further down, it travels within a fibrous loop of the inferior extensor retinaculum alongside the peroneus tertius muscle. 
*   **Digital Expansions:** As the four terminal tendons pass over the metatarsophalangeal joints, the tendons heading to the second, third, and fourth toes are joined on their lateral side by the respective tendons of the extensor digitorum brevis. 
*   **Deep Relations:** The extensor digitorum longus lies directly over the lateral tibial condyle, the anterior surface of the fibula, the distal end of the tibia, the ankle joint, and the extensor digitorum brevis muscle. 
*   **Adjacent Structures:** Medially, it is related to the tibialis anterior and the extensor hallucis longus muscles. Laterally, it is related to the fibular (peroneal) muscles. In the proximal part of the leg, the anterior tibial vessels and the deep fibular nerve run between the extensor digitorum longus and the tibialis anterior.

#### Anatomical Variations
*   **Accessory Slips:** Occasionally, the tendons assigned to the second and fifth toes may be duplicated, or the muscle may send accessory tendinous slips to the metatarsal bones or even the big toe (hallux). 
*   **Peroneus Tertius:** The peroneus (fibularis) tertius muscle is morphologically considered a separated part of the extensor digitorum longus and acts as its fifth tendon. 

#### Clinical Anatomy
*   **Foot Drop:** Because the extensor digitorum longus is innervated by the deep peroneal nerve, an injury to this nerve (commonly near the neck of the fibula) paralyzes the muscles of the anterior compartment. This results in a loss of the power of dorsiflexion, causing the foot to fall into a plantar-flexed position, a clinical condition known as *foot drop*. 
*   **Testing the Muscle:** To clinically test the integrity of the extensor digitorum longus, the physician palpates the muscle on the front of the leg while requesting the patient to actively dorsiflex the foot and extend the toes. 

#### Mnemonic for Anterior Compartment Tendons
To remember the order of structures passing under the extensor retinaculum of the ankle from medial to lateral, use the following mnemonic:
***T***all ***H***imalayas ***A***re ***N***ever ***D***ry ***P***laces.
*   **T** = **T**ibialis anterior
*   **H** = Extensor **H**allucis longus
*   **A** = **A**nterior tibial artery
*   **N** = **N**erve (Deep peroneal/fibular)
*   **D** = Extensor **D**igitorum longus
*   **P** = **P**eroneus tertius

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
