---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 286
---
# Glucose transporters

### Mechanisms of [[Glucose Transport]]

[[Glucose]] cannot diffuse directly across the lipid bilayer of cell membranes. Its entry into cells is mediated by two distinct types of membrane transport systems: 
1. **Sodium and ATP-dependent cotransport system** (Secondary active transport).
2. **Sodium and ATP-independent transport system** (Facilitated diffusion).

> [!warning] Diagram Alert
> Illustration showing the sodium-glucose symport system on the luminal side of enterocytes versus the facilitated uniport diffusion mechanism on the basolateral side

---

### 1. Sodium-Dependent Glucose Transporters (SGLT)
The **SGLT system** is a secondary active transport mechanism that moves glucose against its concentration gradient. It is a symport system that couples the transport of glucose with the transport of sodium ions ($Na^+$). Energy is not used directly by the transporter but is required indirectly to maintain the sodium gradient via the $Na^+$/$K^+$ pump.

| Transporter | Tissue Distribution | Properties & Functions |
| :--- | :--- | :--- |
| **[[SGLT\|SGLT-1]]** | Luminal side of small intestine, [[kidney]] | Responsible for the absorption of glucose and [[galactose]] from the intestinal lumen. |
| **SGLT-2** | Proximal convoluted tubules (PCT) of the kidney | Primarily responsible for the reabsorption of glucose from glomerular filtrate. |

---

### 2. Facilitative Glucose Transporters (GLUT)
The **GLUT family** consists of 14 structurally related isoforms (GLUT-1 to GLUT-14) that mediate the passive, bidirectional transport of glucose down its concentration gradient via facilitated diffusion. 

These are uniporters that operate via a **"ping-pong mechanism"**: Extracellular glucose binds to the transporter (Ping state), causing a conformational change that closes the outer binding site and exposes the inner binding site, releasing glucose into the cytoplasm (Pong state).

#### Tissue Distribution and Functions of Major GLUT Isoforms

| Transporter | Tissue Location | Properties & Functions |
| :--- | :--- | :--- |
| **[[Glucose Transporters\|GLUT-1]]** | Brain, placenta, kidney, colon, [[retina]], [[Red Cells\|erythrocytes]] (RBCs), [[Blood-Brain Barrier\|blood-brain barrier]] | High affinity for glucose (low Km). Responsible for basal glucose uptake in most cells. |
| **GLUT-2** | Serosal (basolateral) surface of intestinal cells, liver sinusoids, Beta cells of pancreas, kidney | Low affinity for glucose (high Km). Allows rapid bidirectional uptake or release of glucose. Acts as a **glucose sensor** in pancreatic $\beta$-cells to regulate [[insulin]] secretion. |
| **GLUT-3** | Neurons, placenta, kidney, brain | Has the highest affinity (lowest Km) for glucose among all GLUTs. Ensures preferential glucose uptake for neuronal survival. |
| **GLUT-4** | [[Physiological Anatomy of Skeletal Muscle\|Skeletal muscle]], heart muscle, adipose tissue | **Insulin-dependent** glucose transporter. Resides in intracellular vesicles and translocates to the plasma membrane when stimulated by insulin. |
| **GLUT-5** | Small intestine (luminal side), testis, sperm, kidney | Primarily functions as a **[[fructose]] transporter**; has poor ability to transport glucose. |
| **GLUT-6** | [[Spleen]], [[Functions of Blood\|leukocytes]] | Pseudogene; possibly has no functional transport activity. |
| **GLUT-7** | Liver smooth endoplasmic reticulum (SER) | Transports free glucose (produced from the cleavage of glucose-6-phosphate) from the ER lumen to the cytoplasm. |
| **GLUT-8** | [[Blastocyst]], testis, brain | Insulin-responsive transporter specifically required for mature spermatozoa and blastocysts. |
| **GLUT-9** | Liver, kidney, intestine | Functions as a urate transporter. |
| **GLUT-10** | Liver, [[pancreas]] | Facilitative glucose transport. |
| **GLUT-11** | [[Heart]], skeletal muscle | Functions as a fructose transporter. |
| **GLUT-12** | [[Geriatric Health Problems\|Prostate]], heart, mammary gland, [[white adipose tissue]] | Insulin-responsive glucose transporter. |

---

### Clinical Significance & Applied Biochemistry

*   **[[Type 2 Diabetes Mellitus]] & [[Metabolic Syndrome|Insulin Resistance]]:** Under normal conditions, insulin binding to its receptor triggers a signaling cascade that causes intracellular GLUT-4 vesicles to translocate to the cell surface. In Type 2 Diabetes, there is a reduction in membrane-bound GLUT-4, leading to insulin resistance in skeletal muscle and adipose tissue, which severely impairs cellular glucose entry.
*   **Renal Glycosuria:** A congenital mutation in the SLC5A2 gene (which codes for SGLT-2) impairs glucose reabsorption in the proximal renal tubules. This causes benign familial renal glycosuria, where patients excrete glucose in urine despite normal blood glucose levels.
*   **Targeted Pharmacotherapy:** Gliflozins (oral hypoglycemic agents) are SGLT-2 inhibitors. They deliberately induce glycosuria to lower blood glucose levels in diabetic patients but carry a risk of urinary tract infections.
*   **Primary Gout:** Defects or mutations in the GLUT-9 transporter (which transports urate) are directly linked to the development of primary gout.

> [!warning] Diagram Alert
> Flowchart illustrating insulin signaling pathway triggering the translocation of GLUT-4 from intracellular vesicles to the plasma membrane in a myocyte or adipocyte

---
### 🧠 Fun Mnemonic to remember the Top 5 GLUTs!

**"1 Blood, 2 Livers, 3 Nerves, 4 Limbs & Fat, 5 Fruits!"**
*   **GLUT-1:** **1 B**lood (RBCs, Blood-brain barrier, Basal uptake)
*   **GLUT-2:** **2** way street in **Livers** & Pancreas (Bidirectional, glucose sensor)
*   **GLUT-3:** **3 Nerves** (Neurons - highest affinity)
*   **GLUT-4:** **4 Limbs & Fat** (Skeletal muscle & Adipose tissue - **Insulin Dependent!**)
*   **GLUT-5:** **5 Fruits** (Fructose transporter)


---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
