---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 718
---

# Renal Infarcts

**Renal infarction** is a relatively common condition, identified in up to 5% of autopsies. It occurs due to the sudden interruption of blood supply to the renal parenchyma, leading to localized tissue death. Because the kidneys possess an **end-arterial circulation** (solid organs with limited collateral blood flow), arterial occlusion typically results in the formation of a classic **white infarct** (also known as an **anaemic infarct**).

#### Etiology and Common Causes
The vast majority of renal infarcts are caused by **thromboemboli**. Due to the high volume of blood flow the kidneys receive, they are a frequent target for emboli originating from the systemic circulation. 

**1. Cardiac Origins (Most Common):**
*   **Mural thrombi** in the left atrium (often secondary to atrial fibrillation or left atrial dilatation).
*   **Myocardial infarction** (leading to left ventricular mural thrombi).
*   **Vegetative endocarditis** (resulting in septic infarcts or sterile embolic showers).

**2. Vascular Origins:**
*   **[[Blood Vessels|Aortic aneurysm]]** (thrombi dislodging from the aneurysmal sac).
*   Advanced **renal artery atherosclerosis**.
*   **Paradoxical embolism** (venous emboli bypassing the lungs via a right-to-left cardiac shunt, such as a patent foramen ovale).

**3. Other Systemic/Hematologic Causes:**
*   **[[Polyarteritis nodosa]]** (PAN) or other forms of necrotizing arteritis.
*   **Sickle cell anaemia**.
*   **Microangiopathic haemolytic anaemias** (such as TTP-HUS or DIC, which produce widespread microthrombi).

> **Mnemonic for Causes of Renal Infarcts: "M-E-A-L-S"**
> *   **M**ural thrombi (Left atrium)
> *   **E**ndocarditis (Vegetations)
> *   **A**neurysm (Aortic) / **A**therosclerosis / **A**rteritis
> *   **L**eft ventricular infarct (Post-MI)
> *   **S**ickle cell anaemia

#### Pathogenesis
When a branch of the renal artery is occluded, the tissue downstream undergoes acute ischaemic injury. Because the kidney is a solid organ, the density of the tissue limits the seepage of blood from adjacent patent capillary beds into the necrotic area. This solid nature prevents significant haemorrhage, thus producing a characteristic **pale infarct** rather than a red (haemorrhagic) infarct. 

> [!warning] Diagram Alert
> Gross morphology of a wedge-shaped pale renal infarct showing subcapsular sparing, an apex pointing towards the medulla, and a distinct hyperaemic border

#### Gross Morphological Features
Renal infarcts are often multiple and may affect both kidneys bilaterally. The macroscopic appearance evolves predictably over time:

| Time Post-Occlusion | Gross Appearance of the Renal Infarct |
| :--- | :--- |
| **First 2 to 3 Days** | The area is red, slightly haemorrhagic, and severely congested. |
| **Day 4** | The centre of the lesion becomes noticeably **pale yellow**. |
| **End of 1 Week** | The infarct becomes typically **anaemic** (white/pale) and is visually **depressed below the surface** of the kidney due to tissue shrinkage. |
| **Chronic/Healed Stage** | Forms a retracted, V-shaped fibrous scar. |

**Key Topographical Features:**
*   **Shape:** Classically **wedge-shaped**.
*   **Orientation:** The base of the wedge rests just under the renal capsule, while the apex points inwards towards the medulla (the site of the occluded vessel).
*   **Subcapsular Sparing:** A very narrow 1-2 mm rim of preserved, viable renal tissue remains directly underneath the capsule. *Reason:* This outermost rim draws its blood supply independently from the capsular vessels rather than the occluded parenchymal arteries.

#### Microscopic Features
Histological examination reveals the hallmark signs of ischaemic cell death and subsequent repair:
1.  **Coagulative Necrosis:** The affected area shows classical features of coagulative necrosis. The fundamental architecture is preserved, leaving behind **ghosts of renal tubules** and **glomeruli** that lack intact nuclei (karyolysis) and cytoplasmic content.
2.  **Inflammatory Reaction:** 
    *   *Early phase:* The sharply defined margins of the infarct are infiltrated by acute inflammatory cells (primarily neutrophils).
    *   *Late phase:* As time progresses, [[macrophages]] infiltrate to clear the necrotic debris, and the periphery gets replaced by proliferating fibrous tissue and granulation tissue.

#### Clinical Outcome
Despite the striking morphological changes, isolated renal infarcts are generally not fatal. The outcome is only lethal or severely compromising if the infarction is **massive and bilateral**, leading to acute renal failure.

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
