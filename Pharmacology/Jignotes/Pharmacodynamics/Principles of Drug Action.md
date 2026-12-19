---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacodynamics
up: 28
---

# Principles of Drug Action

The fundamental concept of pharmacodynamics is that drugs (with the exception of gene-based therapies) cannot impart completely new functions to any system, organ, or cell. They can only alter the pace of ongoing physiological activity. 

Drugs exert their effects on the body through six primary types of action.

> [!warning] Diagram Alert
> Flowchart illustrating the six basic principles of drug action branching out from a central 'Drug Action' node to Stimulation, Depression, Irritation, Replacement, Cytotoxic Action, and Modification of Immune Status.

#### 1. Stimulation
*   **Definition:** The selective enhancement of the activity level of specialized cells.
*   **Key Concept:** While mild to moderate doses increase cellular activity, excessive or prolonged stimulation can exhaust the cells and subsequently lead to depression of that specific function.
*   **Examples:**
    *   Adrenaline stimulates the myocardium, increasing heart rate and contractility.
    *   [[Cholinergic Drugs|Pilocarpine]] stimulates the [[salivary glands]] to increase saliva production.
    *   Picrotoxin stimulates the [[central nervous system]] (CNS) to cause convulsions, which may be followed by [[coma]] (a state of depression) due to severe exhaustion.

#### 2. Depression
*   **Definition:** The selective diminution or suppression of the activity level of specialized cells.
*   **Key Concept:** Many therapeutic agents can act as stimulants on one physiological system while simultaneously acting as depressants on another.
*   **Examples:**
    *   [[Barbiturates]] specifically depress the central nervous system.
    *   Pharmacology/Jignotes/Cvs-Antiarrythmic Drugs/Quinidine depresses the myocardium.

#### 3. Irritation
*   **Definition:** A non-selective, potentially noxious effect exerted primarily on less specialized cells, such as epithelium and connective tissue.
*   **Clinical Implications:**
    *   **Mild Irritation:** Can be used therapeutically to stimulate a local function; for example, bitters applied to the tongue reflexively increase gastric secretion and [[salivary secretion]].
    *   **Strong Irritation:** Highly toxic and causes tissue damage, leading to severe [[inflammation]], corrosion, and cellular [[Tissue Necrosis|necrosis]].

#### 4. Replacement
*   **Definition:** The exogenous administration of natural metabolites, Functional Organization Of The Human Body And Control Of Internal Environment, or their synthetic congeners to compensate for endogenous deficiency states.
*   **Examples:**
    *   [[Insulin]] administration in [[diabetes mellitus]].
    *   [[Dopamine Precursor - Levodopa|Levodopa]] replacement in parkinsonism.
    *   [[Iron]] supplements in iron deficiency anaemia.

#### 5. Cytotoxic Action
*   **Definition:** Selective toxicity directed against invading microorganisms, parasites, or abnormal host cells, attenuating or destroying them without causing significant harm to normal host cells.
*   **Examples:**
    *   **Antibacterial:** [[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin]] against pathogenic bacteria.
    *   **Antiviral:** [[Zidovudine]] against viruses.
    *   **Antimalarial:** [[Chloroquine]] against [[Plasmodium]] parasites.
    *   **Antineoplastic:** [[Cyclophosphamide]] targeting malignant [[Molecualr Basis of Cancer|cancer cells]].

#### 6. Modification of Immune Status
*   **Definition:** Modulating the immune system to prevent or treat diseases, achieving either immune enhancement or immune suppression.
*   **Examples:**
    *   **Enhancement:** Administration of vaccines or antisera to boost immunity.
    *   **Suppression:** Use of [[glucocorticoids]] or other [[immunosuppressants]] to manage autoimmune disorders or prevent [[organ transplant rejection]].

---

### Summary of Drug Actions

| Drug Action | Description | Classic Examples |
| :--- | :--- | :--- |
| **Stimulation** | Enhances the activity of specialized cells. | Adrenaline (heart), Pilocarpine (salivary glands). |
| **Depression** | Diminishes the activity of specialized cells. | Barbiturates (CNS), Quinidine (heart). |
| **Irritation** | Noxious effect on unspecialized cells. | Bitters (mild), Corrosives (severe). |
| **Replacement** | Corrects a deficiency of endogenous substances. | Insulin (diabetes), Iron (anaemia). |
| **Cytotoxic Action** | Selective destruction of parasites or cancer cells. | Penicillin (bacteria), Cyclophosphamide (cancer). |
| **Modification of Immune Status** | Alters host immune response. | Vaccines (enhance), Glucocorticoids (suppress). |

---

**Mnemonic to remember the Basic Principles of Drug Action:**
**S**ome **D**rugs **I**nduce **R**eally **C**ool **M**odifications
*   **S** = Stimulation
*   **D** = Depression
*   **I** = Irritation
*   **R** = Replacement
*   **C** = Cytotoxic action
*   **M** = Modification of immune status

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
