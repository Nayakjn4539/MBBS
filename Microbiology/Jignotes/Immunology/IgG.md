---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 342
---

# Immunoglobulin G

### IgG (IgG)

**IgG** is the major and most abundant class of [[immunoglobulins]] found in the human body, playing a central role in both intravascular and extravascular [[humoral immunity]]. 

#### General Properties
*   **Abundance:** Constitutes **70–80%** of total serum immunoglobulins.
*   **Normal Serum Concentration:** Approximately **8–16 mg/mL**.
*   **Molecular Weight:** 160,000 Daltons (sediments at **7S**).
*   **Half-life:** Approximately **23 days** (the longest half-life among all antibody classes).
*   **Structural Form:** Exists exclusively as a **monomer**.
*   **Heavy Chain Type:** Contains **gamma heavy chains** (γ).

> [!warning] Diagram Alert
> Schematic structure of an IgG molecule showing two heavy chains, two light chains, disulfide bonds, hinge region, and the Fab and Fc fragments with labeled domains (VH, CH1, CH2, CH3).

#### Structure of IgG
*   Composed of two identical **heavy chains** and two identical **light chains** (either kappa chains or lambda chains).
*   **Domains:** Each gamma heavy chain is folded into four globular domains:
    *   One **variable region domain** (**VH**)
    *   Three **constant region domains** (**CH1**, **CH2**, **CH3**)
*   **Hinge Region:** Located between CH1 and CH2, providing molecular flexibility and acting as the site where enzymatic cleavage (e.g., by papain) occurs.
*   **Functional Binding Sites:**
    *   The **antigen binding site** is formed by the variable regions of the heavy and light chains (VH and VL).
    *   The **CH2 domain** binds to **C1q** to initiate the **classical complement pathway**.
    *   The **CH3 domain** mediates adherence to the surface of **[[monocytes]]** and **[[macrophages]]**.

#### Subclasses of IgG
Based on minor differences in the amino acid sequences of the constant region of their heavy chains, IgG is divided into four subclasses:
1.  **IgG1**
2.  **IgG2**
3.  **IgG3**
4.  **IgG4**

#### Biological Functions and Effector Mechanisms
*   **Placental Transfer:** IgG is the *only* class of immunoglobulins capable of crossing the placenta. It binds to specific receptors on placental trophoblasts, providing crucial, naturally acquired **[[passive immunity]]** to the fetus and neonate.
*   **Complement Fixation:** Effectively binds complement proteins (via the CH2 domain) to activate the classical complement pathway, leading to targeted cell lysis of pathogens.
*   **Opsonization:** Coats microbes, enhancing their recognition and engulfment by phagocytes (which possess Fc receptors).
*   **Antibody-dependent cell-mediated cytotoxicity ([[Antibody-Dependent Cellular Cytotoxicity|ADCC]]):** IgG coats target cells (such as virus-infected cells or tumor cells). Effector cells like **NK cells**, **[[Neutrophil Structure and Function|eosinophils]]**, and **macrophages** bind to the **Fc region** of these antibodies and destroy the target cell.
*   **Neutralization:** Highly effective at neutralizing bacterial toxins and viruses, preventing their attachment to susceptible host cells.

> **Mnemonic for IgG Functions: "COPAN"**
> *   **C** - **Complement fixation**
> *   **O** - **Opsonization**
> *   **P** - **Placental transfer** (the only one!)
> *   **A** - **ADCC** mediation
> *   **N** - **Neutralization** of toxins and viruses

#### Clinical and Diagnostic Significance
*   **Indicator of Chronic/Past Infection:** During a specific immune response, [[IgM]] appears first. A rising titer of IgG or the isolated presence of IgG without IgM indicates a late stage, chronic, or past/remote infection.
*   **Laboratory Differentiation:** Treating serum with **2-mercaptoethanol** selectively destroys IgM without affecting IgG antibodies, a method utilized to differentiate recent from past infections.
*   **[[Passive Immunization]]:** Pooled human gamma globulins (predominantly IgG) are used clinically for post-exposure prophylaxis (e.g., Hepatitis B immunoglobulin, Rabies immunoglobulin).
*   **Autoimmune Pathologies:** Pathogenic **IgG autoantibodies** are implicated in several conditions:
    *   **[[Auto-immune hemolytic anemia|Autoimmune hemolytic anemia]]**: Diagnosed by detecting IgG autoantibodies on the surface of red blood cells using the **Coombs test** (antiglobulin test).
    *   **[[Goodpasture syndrome]]**: Characterized by linear deposits of IgG and C3b along the basement membranes of lung alveoli and kidney glomeruli.

### Comparison Table: IgG Profile

| Feature | Characteristic |
| :--- | :--- |
| **Molecular Weight** | 160,000 Daltons |
| **Sedimentation Coefficient** | 7S |
| **Heavy Chain Type** | Gamma (γ) |
| **Valency** | 2 |
| **Percentage of Total Serum Immunoglobulins** | 70% - 80% |
| **Crosses Placenta?** | Yes |
| **Fixes [[Complement System\|Complement]]?** | Yes (Classical Pathway) |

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
