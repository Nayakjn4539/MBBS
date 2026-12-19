---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Nerve
up: 854
---

# Femoral Branch of Genitofemoral Nerve

#### Origin and Root Value
*   **Origin:** The genitofemoral nerve arises from the [[lumbar plexus]] within the abdomen.
*   **Root Value:** Ventral rami of **L1 and L2** spinal nerves.

#### Course and Relations
*   **In the Abdomen:** The main trunk of the genitofemoral nerve pierces the anterior surface of the psoas major muscle (without supplying it) and descends on its anterior surface, deep to the psoas fascia. 
*   **Bifurcation:** Before reaching the inguinal region, it divides into two terminal branches: the genital branch and the femoral branch.
*   **Entry into the Thigh:** The femoral branch descends posterior to the inguinal ligament to enter the upper thigh.
*   **Within the Femoral Sheath:** It enters the thigh within the lateral compartment of the [[femoral sheath]], lying strictly lateral and anterior to the femoral artery.
*   **Termination:** It pierces the anterior wall of the femoral sheath and the fascia lata to become superficial, reaching the subcutaneous tissue.

> [!warning] Diagram Alert
> Course of the genitofemoral nerve emerging from the psoas major muscle, dividing into femoral and genital branches, and entering the lateral compartment of the femoral sheath.

#### Distribution and Nerve Supply
*   **Sensory Supply:** It is a purely cutaneous nerve. It supplies the skin over the upper middle part of the [[femoral triangle]] (the area immediately distal to the mid-inguinal point).
*   **Role in Reflexes:** It forms the **afferent limb** (sensory component) of the cremasteric reflex. When the skin on the medial/upper aspect of the thigh is stroked, the sensory impulse travels via the femoral branch to the spinal cord (L1, L2).

#### Clinical Anatomy
*   **Genitofemoral Neuralgia:** Entrapment or injury to the nerve (often during lower abdominal surgeries, hernia repairs, or appendectomies) can lead to genitofemoral neuralgia, characterized by pain, tingling, or numbness over the anterior upper thigh and the groin.
*   **Cremasteric Reflex Testing:** Clinicians test the integrity of the L1-L2 spinal segments by lightly stroking the skin of the upper inner thigh. A normal response (elevation of the ipsilateral testis) indicates an intact femoral branch (afferent sensory) and genital branch (efferent motor).

#### Comparison of Genitofemoral Nerve Branches

| Feature | Femoral Branch | Genital Branch |
| :--- | :--- | :--- |
| **Type of Fibers** | Purely sensory | Mixed (Motor and Sensory) |
| **Passage into Lower Body** | Passes deep to the inguinal ligament within the femoral sheath | Passes through the deep inguinal ring and the inguinal canal |
| **Area of Supply** | Skin over the upper part of the femoral triangle | Motor to cremaster muscle; Sensory to skin of scrotum/mons pubis |
| **Role in Cremasteric Reflex**| **Afferent limb** (carries the sensation of stroking the skin) | **Efferent limb** (carries the motor impulse to elevate the testis) |

#### Mnemonics

*   **To remember the branches of the Lumbar Plexus:**
    ***I T***wice ***G***et ***L***aid ***O***n ***F***ridays
    *   **I**: Iliohypogastric
    *   **I**: Ilioinguinal
    *   **G**: Genitofemoral
    *   **L**: Lateral cutaneous nerve of the thigh
    *   **O**: Obturator
    *   **F**: Femoral

*   **To remember the Cremasteric Reflex pathway:**
    ***F***eel the thigh, ***G***rab the testis!
    *   **F**emoral branch = **F**eels (Sensory/Afferent)
    *   **G**enital branch = **G**rabs/Moves (Motor/Efferent)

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
