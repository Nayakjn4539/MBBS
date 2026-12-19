---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Circulation
up: 831
---

# Short Saphenous Vein

The short (or small) saphenous vein is the postaxial superficial vein of the lower limb. It is thick-walled because of the presence of smooth muscle and elastic tissues, allowing it to efficiently return blood against gravity.

#### Formation
*   It is formed on the dorsum of the foot by the union of the lateral end of the [[dorsal venous arch]] with the lateral marginal vein.

#### Course and Relations
*   **Ankle Region:** The vein enters the back of the leg by passing *posterior* (behind) to the lateral malleolus.
*   **Lower Calf:** It ascends lateral to the calcaneal tendon (Achilles tendon), lying superficially on the deep fascia and covered only by subcutaneous tissue and skin.
*   **Mid Calf:** It inclines medially to reach the midline of the calf, where it penetrates the deep fascia.
*   **Upper Calf:** After piercing the deep fascia, it ascends on the gastrocnemius muscle and eventually passes between the medial and lateral heads of the gastrocnemius.
*   **Nerve Relation:** Throughout its course in the leg, the short saphenous vein is closely accompanied by the [[sural nerve]].

> [!warning] Diagram Alert
> course and relations of the short saphenous vein from the dorsum of the foot to the popliteal fossa

#### Termination
*   It typically terminates by piercing the deep fascia in the lower part of the [[popliteal fossa]] to open into the popliteal vein.
*   This termination usually occurs 3 to 7.5 cm above the knee joint.
*   **Variations:** Its mode of termination is highly variable; it may join the great saphenous vein in the proximal thigh, or it may bifurcate to join both the popliteal vein and the deep posterior femoral veins. 

#### Tributaries and Communications
*   **Drainage Area:** It drains venous blood from the lateral border of the foot, the heel, and the back of the leg.
*   **Communications:** It connects freely with the great saphenous vein and the deep veins of the leg via direct and indirect perforating veins.

#### Valves
*   The short saphenous vein possesses about 7 to 13 valves to prevent the retrograde flow of blood, with one constant valve situated near its termination.

#### Clinical Anatomy
*   **Varicose Veins:** Incompetence of the valves within the short saphenous vein or its communicating perforators can lead to the pooling of blood, causing the vein to become tortuous and dilated, a clinical condition known as [[varicose veins]].
*   **Surgical Landmark:** Together with the sural nerve, the short saphenous vein serves as a key anatomical guide for the surgical dissection and exploration of the popliteal fossa.
*   **Venous Pump:** Along with other veins of the sole and leg, it participates in the lower limb 'venous pump' system, aiding the propulsion of blood upward against gravity.

#### Mnemonic
To easily remember the key characteristics of the Short Saphenous Vein, remember **"LSP" (Little Saphenous Pathway)**:
*   **L**ateral end of dorsal venous arch & behind **L**ateral malleolus.
*   **S**ural nerve accompanies it.
*   **P**opliteal vein is where it terminates.

#### Comparison between Short and Great (Long) Saphenous Veins

| Feature | Short Saphenous Vein | Great (Long) Saphenous Vein |
| :--- | :--- | :--- |
| **Beginning** | Lateral end of dorsal venous arch | Medial end of dorsal venous arch |
| **Position at ankle** | Posterior to lateral malleolus | Anterior to medial malleolus |
| **Sensory nerve relation** | Sural nerve | Saphenous nerve |
| **Termination** | Popliteal vein | Femoral vein |
| **Number of valves** | 7-13 valves | 15-20 valves |
| **Embryological origin** | Postaxial vein | Preaxial vein |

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
