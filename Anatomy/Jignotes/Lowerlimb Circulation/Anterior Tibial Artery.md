---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Circulation
up: 845
---

# Anterior Tibial Artery

### Origin and Course
The anterior tibial artery is the smaller terminal branch of the [[popliteal artery]]. It begins at the distal border of the popliteus muscle. 

*   **Entry into the Anterior Compartment:** It begins in the posterior (flexor) compartment and enters the anterior (extensor) compartment of the leg by passing between the two heads of the tibialis posterior and through an oval aperture in the proximal part of the interosseous membrane. 
*   **Descent:** It passes medial to the fibular neck and descends on the anterior aspect of the interosseous membrane. As it travels distally, it gradually approaches the tibia and lies directly anterior to it in the lower part of the leg.
*   **Termination:** It ends in front of the ankle joint, located precisely midway between the medial and lateral malleoli, where it changes its name to become the [[dorsalis pedis artery]].

> [!warning] Diagram Alert
> Course and relations of the anterior tibial artery in the anterior compartment of the leg, including its branches and the crossing of the extensor hallucis longus tendon

### Relations in the Leg
The artery is accompanied throughout its course by venae comitantes and the [[deep peroneal nerve]] (deep fibular nerve). Its muscular and tendinous relations change significantly as it descends:

*   **Upper One-Third:** The artery lies deep, situated between the tibialis anterior medially and the extensor digitorum longus laterally. The deep peroneal nerve lies lateral to the artery.
*   **Middle One-Third:** It lies between the tibialis anterior and the extensor hallucis longus. In this segment, the deep peroneal nerve crosses anterior to the artery.
*   **Lower One-Third:** It lies between the extensor hallucis longus and the extensor digitorum longus. Here, it is crossed superficially from the lateral to the medial side by the tendon of the extensor hallucis longus. Distally, the deep peroneal nerve becomes lateral to the artery once again.
*   **At the Ankle:** The artery is covered superficially by the skin, fasciae, and extensor retinacula. 

### Branches
The anterior tibial artery provides essential blood supply to the anterior compartment and surrounding joints. 

| Branch | Description & Distribution |
| :--- | :--- |
| **Posterior tibial recurrent artery** | An inconstant branch that arises before the artery reaches the extensor compartment; ascends anterior to the popliteus to supply the superior tibiofibular joint. |
| **Anterior tibial recurrent artery** | Arises near the posterior recurrent branch, ascends within the tibialis anterior, and ramifies on the front and sides of the knee to join the patellar arterial anastomosis. |
| **Muscular branches** | Numerous branches that supply the adjacent muscles of the anterior compartment; some pierce the deep fascia to supply the overlying skin. |
| **Anterior medial malleolar artery** | Arises approximately 5 cm proximal to the ankle; passes posterior to the tendons of extensor hallucis longus and tibialis anterior to join the medial malleolar network. |
| **Anterior lateral malleolar artery** | Runs posterior to the tendons of extensor digitorum longus and peroneus (fibularis) tertius to join the lateral malleolar network. |

*Mnemonic to remember the branches:* **P**lease **A**llow **M**e **A**nother **A**pple 
(**P**osterior tibial recurrent, **A**nterior tibial recurrent, **M**uscular, **A**nterior medial malleolar, **A**nterior lateral malleolar).

### Surface Marking
The anterior tibial artery can be projected on the surface of the leg by drawing a line joining two specific landmarks:
1.  **Point 1:** 2.5 cm below the medial side of the head of the fibula.
2.  **Point 2:** Midway between the two malleoli on the anterior aspect of the ankle.

### Clinical Anatomy
*   **Surgical Vulnerability:** Because the artery lies directly medial to the fibular neck just after passing through the interosseous membrane, it is highly vulnerable to iatrogenic injury during a tibial osteotomy.
*   **Fasciocutaneous Flaps:** The anterior tibial artery gives off an average of six perforating branches that supply the anterolateral aspect of the leg. These perforators emerge in two longitudinal rows, and a small skin flap based on any of these can be utilized to reconstruct overlying defects on the tibia.
*   **Anatomical Variations:** The artery may occasionally be unusually small, but it is rarely entirely absent. When reduced in size, its function is typically compensated by perforating branches from the posterior tibial or fibular arteries. Conversely, if it is larger than normal, its supply territory may extend into the plantar surface of the foot.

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
