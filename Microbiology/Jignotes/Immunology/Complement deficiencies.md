---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 368
---

### Complement Deficiencies

Defects in the complement system can be broadly classified into two categories based on the specific protein that is absent or malfunctioning. These include **complement protein deficiencies** (involving the actual components of the cascade) and **complement regulatory protein deficiencies** (involving the proteins that keep the cascade in check). Both types lead to compromised host immunity, increasing the susceptibility to specific infections and [[autoimmune diseases]].

#### 1. Complement Protein Deficiencies
Deficiencies in the core proteins of the complement pathways impair the body's ability to clear immune complexes and fight off specific bacterial pathogens.

*   **Classical Pathway Deficiencies (C1 component, C2 component, C4 component)**
    *   **Pathology:** The classical pathway is essential for the clearance of circulating immune complexes. A lack of early classical components leads to the deposition of these complexes in tissues.
    *   **Associated Diseases:** Strong association with **[[Systemic lupus erythematosus]] (SLE)**, collagen vascular diseases, [[glomerulonephritis]], and an increased risk of pyogenic infections. 

*   **Alternative Pathway Deficiencies (Properdin, Factor D)**
    *   **Pathology:** Impairs the early activation of the alternative pathway. 
    *   **Associated Diseases:** Predisposes patients to severe pyogenic infections and recurrent infections by **Neisseria** species.

*   **Common Pathway Deficiency (C3 component)**
    *   **Pathology:** C3 component is the central convergence point for all complement pathways and acts as a major opsonin. 
    *   **Associated Diseases:** Profound susceptibility to severe and **recurrent pyogenic infections**.

*   **Terminal Pathway Deficiencies (C5 component, C6 component, C7 component, C8 component, C9 component)**
    *   **Pathology:** These components form the **Membrane attack complex (MAC)**, which is crucial for directly lysing bacterial cell membranes.
    *   **Associated Diseases:** Highly associated with **disseminated Neisseria infections** (bacteremia with Gram-negative diplococci like meningococci and gonococci) and occasionally [[toxoplasmosis]]. 
    *   *Note:* Isolated C9 component deficiency is generally mild and may not be associated with any particular disease.

#### 2. Complement Regulatory Protein Deficiencies
Without regulatory proteins, the complement system can become overactive, leading to excessive consumption of complement components and collateral damage to host cells.

*   **C1 esterase inhibitor (C1 INH) Deficiency**
    *   **Pathology:** Leads to an overactive classical pathway and unregulated activation of the kinin system, causing excessive production of [[bradykinin]].
    *   **Associated Diseases:** **Hereditary angioneurotic edema (HANE)**, characterized by episodic, non-pruritic swelling of the skin, respiratory tract, and gastrointestinal tract.

*   **Decay accelerating factor (DAF / CD55) and CD59 Deficiencies**
    *   **Pathology:** These proteins are normally anchored to the surfaces of host [[Red Cells|erythrocytes]] to protect them from complement-mediated lysis. 
    *   **Associated Diseases:** Their absence leads to unregulated RBC lysis by the complement system, resulting in **[[Paroxysmal nocturnal hemoglobinuria]] (PNH)**.

*   **Factor I Deficiency**
    *   **Pathology:** Results in a deregulated classical pathway with overconsumption and depletion of the C3 component.
    *   **Associated Diseases:** Presents with **immune complex disease** and recurrent pyogenic infections due to the secondary lack of functional C3.

*   **Factor H Deficiency**
    *   **Pathology:** Causes a deregulated alternative pathway with increased **C3 convertase** activity, also leading to C3 depletion.
    *   **Associated Diseases:** Associated with **immune complex disease** and increased susceptibility to pyogenic infections.

---

#### Summary of Complement Deficiencies

| Deficient Component / Protein | Pathway / Mechanism Affected | Clinical Manifestation / Disease |
| :--- | :--- | :--- |
| **C1 component, C2 component, C4 component** | Classical pathway | Systemic lupus erythematosus (SLE), glomerulonephritis |
| **C3 component** | Common pathway | Severe recurrent pyogenic infections |
| **C5 component to C9 component** | Membrane attack complex (MAC) | Disseminated Neisseria infections, toxoplasmosis |
| **Properdin, Factor D** | Alternative pathway | Neisseria infections, pyogenic infections |
| **C1 esterase inhibitor (C1 INH)** | Overactive classical pathway | Hereditary angioneurotic edema (HANE) |
| **DAF / CD59** | Unregulated RBC lysis | Paroxysmal nocturnal hemoglobinuria (PNH) |
| **Factor I** | Overconsumption of C3 | Immune complex disease, pyogenic infections |
| **Factor H** | Increased C3 convertase activity | Immune complex disease, pyogenic infections |

---

*Mnemonic to Remember Key Deficiencies:*
*   **1, 2, 4 makes SLE sore:** Deficiencies in early classical components (C**1**, C**2**, C**4**) lead to **S**ystemic **L**upus **E**rythematosus.
*   **MAC attacks the Nack:** Deficiencies in the **M**embrane **A**ttack **C**omplex (C5-C9) lead to **N**eisseria infections (meningococcus and gonococcus).
*   **INH-ibits Edema:** Deficiency in C1 **INH**ibitor causes Hereditary Angio**edema**.
*   **DAF goes Dark:** Deficiency in **DAF** causes PNH (characterized by **dark** urine in the morning).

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
