---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 242
---

# Oncogenic DNA Virus - HBV and HCV

# [[Viral Hepatitis B and C\|Hepatitis B Virus]] (HBV) and [[Hepatitis C|Hepatitis C Virus]] (HCV) in Carcinogenesis

Although grouped together clinically due to their shared association with [[Hepatocellular Carcinoma]] (HCC), it is important to note that **[[Hepatitis B|HBV]]** is an **Oncogenic DNA Virus**, whereas **HCV** is an **Oncogenic RNA Virus**. Together, these hepatotropic viruses are responsible for 70% to 85% of all HCC cases worldwide.

### Mechanism of Oncogenesis

The exact molecular mechanism by which HBV and HCV cause liver cancer is multifactorial. Neither virus contains classic, direct-acting viral oncogenes, and the development of malignancy is primarily driven by the consequences of chronic infection.

#### 1. Chronic Inflammation and Regenerative Hyperplasia (Dominant Mechanism)
*   **Hepatocyte Injury:** Persistent viral infection incites repetitive cycles of immune-mediated cell degeneration and [[cell death]].
*   **Compensatory Regeneration:** The continuous destruction of [[Bilirubin Metabolism|hepatocytes]] triggers constant cellular regeneration.
*   **[[Genomic Instability]]:** An increased pool of rapidly dividing cells is highly susceptible to acquiring genetic mutations and DNA damage.

#### 2. Immune-Mediated Effects
*   **Cytokine Release:** Activated immune cells in the liver elaborate various growth factors and [[Cytokines|cytokines]] that promote [[angiogenesis]] and cellular survival.
*   **Apoptosis Inhibition:** Activated [[macrophages]] and other immune cells produce Nuclear Factor-κB (NF-κB), which blocks [[apoptosis]] and permits the survival of mutated hepatocytes.
*   **Immune Evasion:** A defective host immune response to the unresolved viral infection allows the early neoplastic cells to escape immune surveillance.

#### 3. Role of Viral Proteins (HBV Specific)
While HBV integrates its DNA into the host genome, it lacks a consistent pattern of insertional mutagenesis. However, it contributes to oncogenesis through specific viral products:
*   **HBx Protein:** HBV encodes a regulatory element called the HBx protein, which disrupts normal cellular growth control mechanisms.
    *   It causes transcriptional activation of Insulin-like Growth Factor II (IGF-II) and upregulates receptors for Insulin-like Growth Factor I (IGF-I), driving cell proliferation through autocrine stimulation.
    *   It binds to and inactivates the p53 tumor suppressor gene, stripping the cell of its crucial DNA repair and growth-suppressing functions.
    *   It activates various signal transduction pathways that enhance cell survival.

#### 4. Role of Viral Proteins (HCV Specific)
*   As an RNA virus, HCV does not integrate into the host cell genome.
*   It does not encode any known specific viral oncoproteins.
*   Its oncogenic effect is entirely indirect, resulting almost exclusively from the severe [[chronic inflammation]], [[fibrosis]], and ultimately cirrhosis that provides a fertile "soil" for malignant transformation.

---

### Comparison of HBV and HCV in Neoplasia

| Feature | Hepatitis B Virus (HBV) | Hepatitis C Virus (HCV) |
| :--- | :--- | :--- |
| **Viral Genome** | Double-stranded DNA | Single-stranded RNA |
| **Integration into Host DNA** | Yes (random insertion) | No |
| **Key Viral Oncoprotein** | HBx protein | None identified |
| **Pathogenesis of Cancer** | Chronic inflammation + Direct effects of HBx protein | Entirely indirect via chronic inflammation and regenerative hyperplasia |
| **Associated Malignancy** | Hepatocellular Carcinoma | Hepatocellular Carcinoma |

> [!warning] Diagram Alert
> Flowchart illustrating the multistep pathogenesis of hepatocellular carcinoma induced by chronic HBV and HCV infection, highlighting the cycles of chronic hepatitis, immune response, cell death, regenerative hyperplasia, and ultimate genomic mutations

---

### Mnemonic
To remember the mechanisms linking chronic viral hepatitis to cancer, use the mnemonic **C-I-R-R-H-O-S-I-S**:
*   **C** - **Chronic inflammation**
*   **I** - **Integration** of viral DNA (HBV)
*   **R** - **Regenerative hyperplasia**
*   **R** - **[[Reactive oxygen species]]** (from immune cells causing DNA damage)
*   **H** - **HBx protein** effects (HBV)
*   **O** - **Oncogenic pathways** activated (e.g., IGF-II)
*   **S** - **Suppressor gene p53** inactivated
*   **I** - **Immune evasion**
*   **S** - **Survival** of mutated cells (via NF-κB)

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
