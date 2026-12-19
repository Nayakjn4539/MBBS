---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 952
---
# Spinal Meninges

### Overview of Spinal Meninges
The spinal cord is enveloped and protected by three concentric connective tissue membranes collectively known as the spinal meninges. From the outermost layer to the innermost layer, they are the dura mater, the arachnoid mater, and the pia mater. The arachnoid and pia mater are collectively referred to as the leptomeninges. 

> [!warning] Diagram Alert
> Transverse section of the spinal cord showing the three meningeal layers and the epidural, subdural, and subarachnoid spaces

***Mnemonic***: Remember the layers from inside to outside using **PAD**:
*   **P**ia mater (innermost)
*   **A**rachnoid mater (middle)
*   **D**ura mater (outermost)

### The Meningeal Layers

#### 1. Dura Mater (Pachymeninx)
*   **Structure**: It is the outermost, thickest, and toughest fibrous membrane. 
*   **Extent**: Superiorly, it is continuous with the inner meningeal layer of the cranial dura mater at the level of the foramen magnum. Inferiorly, the dural sac tapers and ends at the level of the second sacral vertebra (S2).
*   **Nerve Root Sheaths**: As the anterior and posterior spinal nerve roots exit the vertebral canal through the intervertebral foramina, the dura mater extends over them, providing a protective tubular dural sheath.

#### 2. Arachnoid Mater
*   **Structure**: A thin, delicate, transparent, and avascular cobweb-like membrane lying intermediate between the dura and pia mater.
*   **Extent**: Like the dura mater, the arachnoid sac extends distally to the lower border of the second sacral vertebra (S2). 
*   **Position**: It is separated from the dura mater by a potential capillary space (subdural space) and from the pia mater by a wide fluid-filled space (subarachnoid space).

#### 3. Pia Mater
*   **Structure**: The innermost, delicate, highly vascular membrane that intimately invests the surface of the spinal cord and dips into the anterior median fissure.
*   **Modifications**: The pia mater presents two major structural modifications that anchor and stabilize the spinal cord:
    *   **Ligamentum denticulatum**: These are two lateral vertical fibrous bands found on each side of the spinal cord. They feature 21 tooth-like processes that pierce the arachnoid to attach to the inner surface of the dura mater, suspending the spinal cord securely. The lowest process lies between the T12 and L1 spinal nerves.
    *   **Filum Terminale**: A fine, thread-like downward prolongation of the pia mater from the conus medullaris (termination of the spinal cord).
        *   *Filum terminale internum*: The upper 15 cm portion lying within the dural sac. It ends at the level of S2.
        *   *Filum terminale externum*: The lower 5 cm portion extending outside the dural sheath and attaching to the periosteum of the first coccygeal segment.

### Meningeal Spaces
The arrangement of the three spinal meninges creates three distinct spaces, each with specific anatomical and clinical importance.

| Space | Location | Contents |
| :--- | :--- | :--- |
| **Epidural (Extradural) Space** | Between the bony wall of the vertebral canal (periosteum/ligaments) and the spinal dura mater. | Loose areolar tissue, semi-liquid fat, spinal arteries, and the internal vertebral venous plexus. |
| **Subdural Space** | A potential space situated between the dura mater and the arachnoid mater. | A minimal amount of interstitial/serous fluid. |
| **Subarachnoid space** | A wide space located between the arachnoid mater and the pia mater. | Contains **[[cerebrospinal fluid]]** (CSF), arachnoid trabeculae, radicular vessels, and the nerve roots of the cauda equina. Ends at the S2 vertebral level. |

### Clinical Anatomy

#### Lumbar Puncture (Spinal Tap)
A **[[lumbar puncture]]** is a critical diagnostic and therapeutic procedure used to extract CSF or administer drugs (like spinal anesthesia) into the subarachnoid space. 
*   **Landmark**: It is performed in the lower lumbar region, usually between the L3 and L4 or L4 and L5 vertebral spines, well below the termination of the spinal cord (which ends at L1 in adults and L3 in children) to avoid cord injury.
*   **Structures Pierced**: To reach the subarachnoid space, the needle sequentially pierces the following layers,:
    1.  Skin
    2.  Superficial fascia (subcutaneous tissue)
    3.  Supraspinous ligament
    4.  Interspinous ligament
    5.  Ligamentum flavum
    6.  Areolar tissue with internal vertebral venous plexus (Epidural space)
    7.  Dura mater
    8.  Arachnoid mater 
    9.  Subarachnoid space

#### Epidural Anesthesia
*   **Lumbar Epidural**: The procedure follows the exact same pathway as a lumbar puncture, but the needle must stop in the epidural space (after piercing the ligamentum flavum) and strictly *must not* penetrate the dura mater. 
*   **Caudal Epidural**: Anesthetic solutions are injected into the sacral canal via the sacral hiatus. The needle passes through the posterior sacrococcygeal ligament. This effectively blocks the sacral and lower lumbar nerve roots, providing painless childbirth or perineal anesthesia.

#### Meningitis
Inflammation of the leptomeninges (pia and arachnoid mater) due to viral, bacterial (pyogenic), or tubercular infections is called meningitis. It presents classically with high fever, marked headache, photophobia, neck rigidity, and altered CSF biochemistry (e.g., increased protein and cellular content, decreased sugar).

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
