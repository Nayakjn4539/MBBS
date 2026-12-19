---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 513
---

# Serous Pericardium

The serous pericardium is a closed, fibroserous sac that lies within the middle mediastinum and forms the inner lining of the pericardial cavity. During embryonic development, the Heart and the roots of the Great vessels invaginate into this serous sac without causing any breach in its continuity. 

#### Layers of the Serous Pericardium
The serous pericardium is composed of a continuous serous membrane that is divided into two layers based on its location:

1.  **Parietal Layer:** This layer is adherent to the inner surface of the outer fibrous pericardium. 
2.  **Visceral Layer (Epicardium):** As the heart invaginates the sac, this layer becomes intimately adherent to the outer surface of the cardiac muscle, forming the epicardium. The last portion of the heart to enter the sac during development is the region of the atria, which is where the visceral pericardium reflects back upon itself to become the parietal pericardium.

#### Pericardial Cavity
The potential space enclosed between the parietal and visceral layers of the serous pericardium is called the pericardial cavity. Under normal conditions, it contains a small amount of serous pericardial fluid. This fluid functions to lubricate the opposing surfaces of the serous pericardium, allowing the heart to beat frictionlessly within the mediastinum.

> [!warning] Diagram Alert
> schematic representation of the heart enclosed within the layers of the serous pericardium showing the reflection of the visceral and parietal layers and the pericardial cavity

#### Sinuses of the Pericardium
The reflections of the visceral layer of the serous pericardium around the great vessels form specialized spaces or recesses known as pericardial sinuses. 

| Feature | Transverse Pericardial Sinus | Oblique Pericardial Sinus |
| :--- | :--- | :--- |
| **Definition** | A continuous space located between the arterial and venous tubular reflections of the serous pericardium. | A blind-ending cul-de-sac formed by the reflections of the serous pericardium surrounding the pulmonary veins. |
| **Anterior Boundary** | Ascending aorta and pulmonary trunk. | Left atrium. |
| **Posterior Boundary** | Superior vena cava. | Esophagus. |
| **Lateral Boundaries** | Open on both sides. | Right and left pairs of pulmonary veins. |
| **Inferior Boundary** | Left atrium. | Inferior vena cava (to the right and below). |
| **Clinical Significance** | During cardiac surgery, a ligature can be passed through this sinus to clamp the aorta and pulmonary trunk. | Provides extra space allowing for the expansion of the left atrium during the cardiac cycle. |

> **Mnemonic for Transverse Sinus Boundaries:** 
> *Apes Play So Vigorously!*
> **A**nterior: **A**orta & **P**ulmonary trunk
> Posterior: **S**uperior **V**ena cava

#### Nerve Supply
The innervation of the serous pericardium differs strictly between its two layers:

*   **Parietal Layer:** Innervated by the [[Phrenic nerve]] (C3, C4, C5), which contains sensory nerve fibers. Due to this shared innervation with the supraclavicular nerves (C3, C4), pain from the parietal pericardium is classically referred to the tip of the shoulder.
*   **Visceral Layer (Epicardium):** Innervated by the autonomic nervous system via the cardiac plexuses (sympathetic and parasympathetic/vagus nerves). Like the heart itself, this layer is generally insensitive to somatic pain but sensitive to ischemia.

#### Applied Clinical Anatomy

*   **Pericarditis:** An inflammatory condition of the pericardium. It can be caused by viral or bacterial infections, or manifest after a myocardial infarction. It produces a sharp chest pain that may radiate to the shoulder due to phrenic nerve irritation.
*   **Cardiac tamponade:** A life-threatening condition caused by a rapid accumulation of excess fluid or blood within the relatively fixed fibrous and serous pericardial sac. The accumulating fluid compresses the heart chambers, severely impairing venous return and cardiac output.
*   **Pericardiocentesis:** A surgical or emergency procedure to aspirate accumulated fluid from the pericardial cavity. The needle is typically inserted in the left 4th or 5th intercostal spaces just lateral to the sternum, or passed upwards and posteriorly from the left xiphicostal angle, directing it toward the left shoulder.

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
