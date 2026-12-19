---
status: pending
tags: []
subject: Biochemistry
topic: Clinical Enzymology
up: 145
---

# Lipase

### Basic Biochemistry & Classification

Lipase is a critical digestive enzyme belonging to the class of **Hydrolases** (enzymes that cleave covalent bonds using water) and the subclass of **Esterases**. 

*   **Primary Function:** It catalyzes the hydrolytic cleavage of ester bonds in dietary triacylglycerol (triglycerides), breaking them down into beta-monoglyceride (2-monoacylglycerol) and free [[fatty acids]]. 
*   **Cofactor Requirement:** The presence of [[Calcium]] ($Ca^{2+}$) is required to activate the enzyme.
*   **Secretion & Storage:** In the pancreas, it is synthesized as an inactive zymogen to prevent auto-digestion and cellular damage. It requires activation in the intestinal lumen.

> [!warning] Diagram Alert
> A chemical flowchart showing the hydrolysis of a Triacylglycerol molecule by Lipase into a 2-Monoacylglycerol and two Free Fatty Acids.

### Types of Lipases in the Body

While Pancreatic lipase is the primary focus in clinical enzymology, several other lipases play distinct physiological roles:

| Enzyme | Source/Location | Key Function & Clinical Note |
| :--- | :--- | :--- |
| **Pancreatic lipase** | Exocrine [[Pancreas]] | Major digestive enzyme for dietary lipids. Clinically measured in serum to detect pancreatic damage. |
| **[[Lipoprotein lipase]] (LPL)** | Capillary walls of adipose and muscle tissue | Clears circulating [[chylomicrons]] and [[Very low density Lipoprotein\|VLDL]] by hydrolyzing their triglycerides. Requires ApoC-II and [[Heparin]] for activation. |
| **[[Hormone-sensitive lipase]] (HSL)** | Intracellular (Adipose tissue) | Hydrolyzes stored triglycerides during fasting. *Activated* by [[Epinephrine]]/[[Glucagon]] (phosphorylated state). *Inhibited* by [[Insulin]]. |
| **Lingual lipase & Gastric lipase** | Mouth & Stomach | Initiates lipid digestion (especially short and medium-chain fatty acids). Crucial in neonates for digesting milk fat. |

### Clinical Significance & Diagnostic Utility 

In clinical enzymology, serum Lipase is a premier biomarker for evaluating pancreatic pathology. Normal blood contains very low levels of this enzyme, but cellular damage allows it to leak into the systemic circulation.

#### 1. [[Acute Pancreatitis]]
Serum lipase levels become highly elevated during episodes of acute pancreatitis. 
*   **Kinetics:** Levels rise rapidly, peak, and persist in the blood for **7-14 days** following the acute insult.
*   **Advantage over [[Pancreatic amylase|Amylase]]:** 
    *   **Higher Specificity:** Lipase is entirely specific to pancreatic damage, whereas amylase can be elevated in salivary gland diseases (e.g., [[mumps]]/parotitis) and other non-pancreatic conditions.
    *   **Longer Diagnostic Window:** Lipase lingers in the blood much longer than amylase (which normalizes in roughly 7-10 days), making it highly reliable for patients who present to the hospital days after the onset of pain.

#### 2. Other Causes of Elevated Lipase
While primarily indicating acute pancreatitis, moderate elevations can also be noted in:
*   [[Carcinoma of pancreas]]
*   Biliary diseases (e.g., gallstone obstruction)
*   Perforating peptic ulcer
*   Cirrhosis of liver

### Laboratory Estimation of Serum Lipase

Assaying serum lipase has historically been challenging due to the need for a lipid-water interface, but specific methods exist:

*   **Cherry-Crandall Method (Titrimetric):** Uses an olive-oil emulsion as the substrate. The lipolytic activity is determined by measuring the amount of 0.05 M NaOH required to neutralize the free fatty acids produced by 1 mL of serum incubated at 37Â°C. 
    *   *Reference Range:* 1.0 to 1.5 units %
*   **Seligman and Nachlas Method (Colorimetric):** A faster, modern alternative.
    *   *Reference Range:* 9.0 to 20 m-IU

### Mnemonic for Clinical Memorization

To remember why we prefer Lipase over Amylase for suspected pancreatitis, remember **LIPASE**:
*   **L** - **L**ingers Longer (persists 7-14 days in serum)
*   **I** - **I**ndicator of acute pancreatitis
*   **P** - **P**ancreas highly specific
*   **A** - **A**mylase alternative (superior specificity)
*   **S** - **S**alivary gland disease negative (unlike amylase, it stays normal in mumps!)
*   **E** - **E**sterase activity (cleaves ester bonds)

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
