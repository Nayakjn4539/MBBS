---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Muscles
up: 689
---

# Pelvic Fascia

### Definition and Overview
The Pelvic fascia is distributed within the extraperitoneal space of the pelvis. It is a continuous layer of connective tissue that lines the walls and floor of the pelvic cavity and reflects onto the pelvic organs. 

The fascia is functionally and anatomically divided into two primary components:
1. **Parietal Pelvic Fascia:** Covers the muscles lining the lateral pelvic wall and the pelvic floor.
2. **Visceral Pelvic Fascia (Endopelvic Fascia):** Surrounds and supports the pelvic viscera.

> [!warning] Diagram Alert
> coronal section of the pelvis showing the reflection and continuity between the parietal pelvic fascia on the lateral walls and the visceral pelvic fascia enveloping the pelvic organs

### Principles of Distribution
The thickness and characteristics of the pelvic fascia vary depending on the structure it covers:
*   **Over non-expansile structures:** It is dense and membranous (e.g., over the lateral pelvic wall).
*   **Over expansile/mobile structures:** It is loosely arranged and cellular to allow for expansion and movement (e.g., over the bladder, rectum, and [[Pelvic diaphragm]]).
*   **Relationship to bone:** The fascia generally does not extend over bare bone; instead, it fuses with the periosteum at the margins of the muscles it invests. 
    * *Exception:* The fascia of Waldeyer is an exception, extending directly from the sacrum to the ampulla of the rectum.

---

### Parietal Pelvic Fascia
The parietal pelvic fascia forms a strong, adherent membrane over the muscles of the pelvic wall and floor. It is attached along a continuous line from the iliopectineal line down to the inferior border of the pubic bone. It is subdivided based on the muscles it covers:

#### 1. Obturator Fascia
*   Covers the pelvic (medial) surface of the [[Obturator internus]] muscle.
*   **Tendinous Arch of Levator Ani:** A thickened linear band along the obturator fascia that provides the origin for the [[Levator ani]] muscle.
*   Below the origin of the levator ani, the obturator fascia forms the lateral wall of the ischio-anal fossa and creates the fascial tunnel known as the pudendal canal.

#### 2. Piriformis Fascia
*   A very thin fascial layer covering the pelvic surface of the piriformis muscle.
*   It fuses with the periosteum of the anterior sacrum at the margins of the anterior sacral foramina.
*   **Neurovascular Relations:** The sacral plexus lies *external* to the pelvic fascia, meaning the nerves do not need to pierce the fascia to exit the pelvis. In contrast, the gluteal vessels lie *internal* to the fascia and must pierce it to pass out of the pelvic cavity.

#### 3. Fascia over the Pelvic Diaphragm (Levator Ani)
*   **Superior Fascia:** A markedly thick layer covering the superior (pelvic) surface of the levator ani. It attaches anteriorly to the posterior body of the pubis, extends laterally blending with the obturator fascia, and continues posteriorly to blend with the piriformis fascia. Medially, it blends with the visceral pelvic fascia.
*   **Inferior Fascia:** A thinner layer covering the inferior (perineal) surface of the levator ani. It forms the sloping medial wall of the ischio-anal fossa.

#### 4. Presacral Fascia
*   Covers the anterior aspect of the sacrum, completing the posterior wall of the parietal envelope.

> **Mnemonic for Parietal Pelvic Fascia Components:**
> **POPS** 
> **P**iriformis fascia
> **O**bturator fascia
> **P**elvic diaphragm fascia (Superior/Inferior)
> **S**acral (Presacral) fascia

---

### Visceral Pelvic Fascia (Endopelvic fascia)
The visceral pelvic fascia is a continuation of the parietal fascia that sweeps medially to envelop the extraperitoneal segments of the pelvic organs (e.g., urinary bladder, rectum, and reproductive organs).

#### Structural Characteristics
*   **Distensible Organs:** Around organs that must expand (bladder, rectum, vagina), the fascia is loose, cellular, and permits distention.
*   **Non-distensible Organs:** Around structures like the prostate, the fascia forms a dense, fibrous sheath.

#### Ligamentous Condensations
In specific regions, the endopelvic fascia condenses to form robust fibromuscular ligaments that serve as the primary mechanical support for the pelvic viscera, crucial for preventing pelvic organ prolapse. 
*   These ligaments provide a conduit for neurovascular elements passing from the lateral pelvic side walls to the organs.
*   **Examples:** The cardinal ligaments, uterosacral ligaments, and puboprostatic/pubovesical ligaments.

#### Regional Fascial Planes (Clinical Significance)
*   **Prostato-seminal Fascia (Denonvilliers' Fascia):** A dense condensation of fascia separating the prostate and seminal glands anteriorly from the rectum posteriorly.
*   **Lateral Prostatic and Rectal Fasciae:** The endopelvic fascia continues posteriorly over the lateral aspect of the prostate as the lateral prostatic fascia, and further backward over the rectum as the lateral rectal fascia.

### Summary Table: Parietal vs. Visceral Pelvic Fascia
| Feature | Parietal Pelvic Fascia | Visceral Pelvic Fascia (Endopelvic Fascia) |
| :--- | :--- | :--- |
| **Coverage** | Lateral pelvic walls and pelvic floor (muscles). | Envelops the pelvic viscera (organs). |
| **Consistency** | Dense and membranous. | Loose/cellular over distensible organs; dense over non-distensible organs. |
| **Key Components** | Obturator, Piriformis, Pelvic Diaphragm, and Presacral fasciae. | Prostato-seminal fascia, lateral rectal fascia, ligamentous condensations. |
| **Clinical Role** | Forms the tendinous arch for muscle origin and the pudendal canal. | Forms true suspensory ligaments (e.g., cardinal, uterosacral) to prevent organ prolapse. |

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
