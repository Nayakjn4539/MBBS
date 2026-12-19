---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 344
---

# Immunoglobulin M

### IgM (IgM)

**IgM** (IgM) is a major class of antibody that plays a critical role in the primary immune response and acts as the first line of defense against blood-borne pathogens. 

#### 1. Structure and Biochemistry
*   **Heavy Chain Type:** $\mu$ (mu) chain.
*   **Pentameric Configuration:** It is a pentamer consisting of 5 immunoglobulin subunits joined together at the Fc region by one molecule of J chain.
*   **Valency:** Because of its pentameric structure, the total valency (number of antigen-binding sites) of IgM is 10.
*   **Domains:** Each heavy chain of IgM has four constant region domains (CH1, CH2, CH3, and CH4), unlike the three domains seen in the heavy chains of IgG.
*   **Molecular Weight:** It is the largest immunoglobulin, with a molecular weight of approximately 900,000 (19S globulin), making it a macroglobulin.

> [!warning] Diagram Alert
> pentameric structure of immunoglobulin m showing five y-shaped subunits joined at their bases by a central j chain

#### 2. Distribution and Properties
| Property | Characteristic Feature |
| :--- | :--- |
| **Normal Serum Level** | 0.5 - 2 mg/mL. |
| **Percentage in Serum** | Constitutes 5 - 8% of total serum immunoglobulins. |
| **Half-life** | 5 days. |
| **Distribution** | Predominantly intravascular (80% is found in the bloodstream). |
| **Heat Stability** | Heat labile (destroyed at 56°C for 30 minutes). |

#### 3. Functions and Clinical Significance
*   **First Responder:** IgM is the first [[Immunoglobulins|immunoglobulin]] to appear in the serum in response to an [[antigen]] exposure (primary immune response).
*   **Fetal Synthesis:** It is the earliest immunoglobulin to be synthesized by the [[Human Chorionic Gonadotropin|fetus]], starting at approximately 20 weeks of gestation.
*   **Indicator of Congenital Infection:** Because of its large size, IgM cannot pass through the placenta. Therefore, the detection of IgM in the serum of a newborn is a highly useful diagnostic indicator of a congenital infection (such as [[syphilis]], [[rubella]], [[HIV  AIDS|HIV]], or [[toxoplasmosis]]).
*   **Defense Against Bacteremia:** IgM is largely restricted to the bloodstream and provides vital protection against blood invasion by microorganisms. A deficiency in IgM is frequently associated with [[Sepsis|septicemia]].
*   **Complement Fixation:** It is highly efficient in triggering the [[complement system]] via the classical pathway.
*   **Cell Surface Receptor:** A monomeric form of IgM appears on the surface of unstimulated [[B lymphocytes]], where it acts as a recognition receptor for antigens.
*   **Pathogen Elimination:** Extremely effective at mediating agglutination, opsonization, and bactericidal action.

#### 4. Notable Examples of IgM Antibodies
Several classic and clinically important antibodies are naturally occurring IgM molecules:
1.  **Isohaemagglutinins:** Anti-A and Anti-B blood group antibodies.
2.  **[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis|Rheumatoid factor]]:** An autoantibody found in autoimmune conditions.
3.  **Typhoid Antibodies:** Antibodies directed against the [[Typhoid\|Salmonella]] 'O' antigen ([[Septic Shock|endotoxin]]).
4.  **Wassermann reaction (WR) antibodies:** Antibodies produced in syphilis.
5.  **Cold agglutinins:** IgM autoantibodies that agglutinate human [[Red Cells|erythrocytes]] at 0°C to 4°C, characteristically seen in [[atypical pneumonia]] caused by [[Mycoplasma pneumoniae]].

#### 5. Laboratory and Diagnostic Aspects
*   **Sensitivity to 2-mercaptoethanol:** Treatment of patient serum with 2-mercaptoethanol selectively destroys IgM by cleaving its disulfide bonds, without affecting IgG. This technique is utilized for the differential estimation of IgG and IgM antibodies.
*   **Diagnostic Pathology:** In patients with African sleeping sickness (caused by [[Trypanosoma brucei]]), [[cerebrospinal fluid]] examination reveals characteristic Mott cells (also known as Morula or Mulberry cells). These are abnormal plasma cells containing large eosinophilic inclusions of IgM immunoglobulins.

> **Mnemonic to Remember IgM Facts: "M-A-C-R-O"**
> *   **M** – **M**acroglobulin (largest antibody, pentamer).
> *   **A** – **A**cute infection marker (first to respond).
> *   **C** – **C**omplement fixation (highly efficient).
> *   **R** – **R**eceptor on B-cells (monomeric form).
> *   **O** – **O**ffspring indicator (presence in newborn means congenital infection, cannot cross placenta).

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
