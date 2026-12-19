---
status: pending
tags: []
subject: Pharmacology
topic: Antimicrobials
up: 891
---

# Colistin

### Colistin (Polymyxin E)

**Colistin**, also known as **Polymyxin E**, belongs to the polymyxins class of antimicrobial agents. It is a highly potent agent that functions as a cell envelope disruptor, primarily targeting the outer membrane of gram-negative bacteria. Due to its significant toxicity profile, its use was historically limited; however, it has re-emerged as a critical **salvage therapy** for multidrug-resistant infections.

#### Formulation and Administration

- **Prodrug Form:** Colistin is exclusively administered in the clinical setting as a prodrug known as colistimethate sodium (CMS).
- **Routes of Administration:**
  - **Intravenous (IV):** Used for severe systemic infections.
  - **Inhalational (Nebulized):** Used as an adjunct treatment for respiratory infections or for prophylaxis.

> [!warning] Diagram Alert
> Flowchart showing the conversion of the inactive prodrug colistimethate sodium (CMS) into the active drug colistin in the body, highlighting its action on the outer membrane of gram-negative bacteria.

#### Clinical Indications

Colistin is reserved for serious infections where safer, more effective alternatives have failed or when the pathogen is broadly resistant (e.g., MDR gram-negative organisms and carbapenemase-producing strains).

- **Urinary Tract Infections:** Colistimethate sodium (CMS) is specifically recommended over [[polymyxin B]] for the treatment of severe [[Treatment of Urinary Tract Infections|urinary tract infections]] because of its renal clearance properties.
- **Respiratory Infections:**
  - **Inhaled colistin** is utilized as an adjunctive treatment for [[pneumonia]].
  - Used for [[Mycobacterium Tuberculosis#Prophylaxis|prophylaxis]] against infections in high-risk patients, such as lung transplant recipients and patients with [[cystic fibrosis]].
- **Systemic and Deep Tissue Infections:** Administered for severe, multidrug-resistant bacteremia, [[Infective Endocarditis|endocarditis]], meningitis, ventriculitis, [[cellulitis]], [[burns]], and bone and joint infections.
- **Combination Therapy:** To increase efficacy and prevent further resistance, colistin is frequently combined with other antimicrobials such as carbapenems, [[tetracyclines]], or [[aminoglycosides]].

#### Comparison: Colistin (CMS) vs. Polymyxin B

While both belong to the polymyxins class, their clinical preference differs based on the site of infection.

| Feature                   | Colistin (Colistimethate Sodium / CMS)      | Polymyxin B                       |
| :------------------------ | :------------------------------------------ | :-------------------------------- |
| **Primary Preferred Use** | Infections originating in the urinary tract | Most systemic infections          |
| **Formulation**           | Administered as a prodrug (CMS)             | Administered as active drug       |
| **Inhalational Use**      | Commonly nebulized for pulmonary issues     | Less commonly used via inhalation |

#### Adverse Effects

The systemic use of colistin requires meticulous dosing and continuous monitoring to maximize safety and mitigate severe adverse reactions. The two major dose-limiting toxicities are:

1.  Nephrotoxicity: A highly significant risk that requires careful monitoring of renal function and appropriate dose adjustments.
2.  Neurotoxicity: Manifests as neurological impairments, notably **muscle weakness** and **slurred speech**.

> **Mnemonic for Colistin Toxicities:**
> Remember the **2 N's** of Colisti**N**:
> **N**ephrotoxicity
> **N**eurotoxicity

---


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
