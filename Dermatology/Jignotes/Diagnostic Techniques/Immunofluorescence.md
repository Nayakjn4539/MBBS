---
status: pending
tags: []
subject: Dermatology
topic: Diagnostic Techniques
up: 16
---

# Immunofluorescence

### Immunofluorescence (Direct and Indirect)

Immunofluorescence is a critical diagnostic technique utilized extensively in dermatology to evaluate chronic blistering dermatoses and autoimmune connective tissue diseases. The diagnosis of these noninherited, autoimmune-mediated conditions relies heavily on identifying specific patterns of autoantibody deposition. 

There are two primary types of immunofluorescence tests: **Direct** and **Indirect**.

#### Direct Immunofluorescence (DIF)
Direct immunofluorescence is performed directly on the patient's skin biopsy to detect tissue-bound autoantibodies (such as [[IgG]], [[IgM]], and [[IgA]]) and complement deposits (like C3).

*   **Specimen Collection**: Biopsies should be taken from perilesional skin or nonbullous lesional skin, as blistered skin often yields false-negative results because the tissue architecture is already destroyed. Lower extremity skin should be avoided if possible, as it is more prone to false-negative reactions.
*   **Transport Medium**: Specimens must be transported in normal saline (if processed within 24 hours) or placed in Michel's transport medium to preserve the immune reactants.

#### Indirect Immunofluorescence (IIF)
Indirect immunofluorescence is performed on the patient's serum to detect and quantify circulating autoantibodies. 
*   **Substrates Used**: The patient's serum is incubated with specialized tissue substrates such as monkey esophagus, guinea pig esophagus, or normal human skin. 
*   **Utility**: IIF is valuable for confirming the diagnosis and, in some conditions, the titer of the circulating antibodies correlates with disease severity.

> [!warning] Diagram Alert
> Illustration showing the procedural difference between DIF (fluorophore-tagged anti-human antibody binding directly to patient's biopsied tissue) and IIF (patient's serum antibodies binding to a commercial tissue substrate, followed by a fluorophore-tagged secondary antibody)

#### Key Parameters Assessed in Immunofluorescence
When interpreting an immunofluorescence report, three critical parameters must be evaluated:
1.  **Type of immunoreactants deposited**: IgG, IgM, IgA, or C3.
2.  **Location of the deposit**: Intraepidermal space, dermoepidermal junction (DEJ), tip of the dermal papillae, or around dermal blood vessels.
3.  **Pattern of the deposit**: Classified primarily as linear, granular, or fishnet (intercellular).

#### Specialized Immunofluorescence Techniques
*   **Salt-Split-Skin Preparation**: Utilizing a 1M solution of sodium chloride (NaCl), the skin predictably splits at the level of the lamina lucida. This helps determine the exact site of autoantibody deposition (whether the immune deposits localize to the roof/epidermal side or the floor/dermal side of the split).
*   **Serration Pattern Analysis**: Carefully analyzing the pattern of immunoglobulin deposition can reveal an n-serrated pattern (corresponding to a split above the basal lamina) or a u-serrated pattern (corresponding to a sub-lamina densa split). This can sometimes make salt-split-skin tests unnecessary.

#### Immunofluorescence Patterns in Specific Dermatoses

| Disease Entity | Direct Immunofluorescence (DIF) Findings | Indirect Immunofluorescence (IIF) Findings |
| :--- | :--- | :--- |
| **[[Pemphigus Vulgaris]]** | IgG and C3 deposited in the intercellular space of the epidermis; classic **fishnet pattern** (seen in 100% of patients). | Circulating IgG antibodies directed against the intercellular cementing substance. **Titer correlates with disease activity**. |
| **[[Bullous Pemphigoid]]** | Continuous **linear deposition** (tubular or toothpaste pattern) of IgG and/or C3 at the dermoepidermal junction (DEJ). | Circulating IgG antibasement membrane zone antibodies (positive in 70-90% of cases). **Titer does *not* correlate with disease activity**. |
| **[[Dermatitis Herpetiformis]]** | **Granular deposits** of IgA at the tips of the dermal papillae in uninvolved skin. | Usually negative. Circulating IgA antibasement membrane zone antibodies are demonstrable in only 2% of cases. |
| **[[Systemic Lupus Erythematosus]] (SLE)** | **Linear deposit** of IgG, IgM, IgA, and C3 at the DEJ and perivascularly (known as a positive Lupus band test). | Detects antinuclear antibodies (ANA) with specific patterns (e.g., peripheral/rim staining). |
| **[[Lichen Planus]]** | Clumped deposits of IgM (sometimes IgA, IgG, C3) corresponding to colloid bodies in the deep dermis; dense, shaggy [[fibrinogen]] along the basement membrane zone (BMZ). | Usually negative or not diagnostically applicable. |

*Mnemonic for High-Yield Blistering IF Patterns:*
*   **P**emphigus = **P**ointy **F**ishnet (**I**ntercellular **S**pace) $\rightarrow$ *Titer **P**arallels severity.*
*   **B**ullous **P**emphigoid = **B**asement membrane **P**aint (**L**inear band at DEJ) $\rightarrow$ *Titer **B**ad predictor of severity.*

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
