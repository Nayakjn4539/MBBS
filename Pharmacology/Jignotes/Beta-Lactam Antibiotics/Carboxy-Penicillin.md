---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 948
---

# Carboxy-Penicillin

# Carboxypenicillins

**Carboxypenicillins** belong to the class of extended-spectrum **antipseudomonal penicillins**, which are a subgroup of **beta-lactam antibiotics**. They were specifically developed to expand the antimicrobial spectrum of standard penicillins to include difficult-to-treat Gram-negative bacilli, most notably ***[[Pseudomonas aeruginosa]]***. 

### Chemical Characteristics and Pharmacokinetics
* **Chemical Structure:** The addition of a carboxy group to the penicillin nucleus gives these molecules a negative charge. This specific structural modification confers maximum water solubility.
* **Mechanism of Action:** Like all **beta-lactam antibiotics**, they are bactericidal. They exert their effect by binding to **penicillin-binding proteins** (PBPs) located inside the bacterial cell wall, subsequently inhibiting bacterial **cell wall synthesis** and leading to cell lysis.
* **Excretion:** The active moieties are excreted rapidly in the urine, achieving high and effective concentrations in the urinary tract.

> [!warning] Diagram Alert
> Chemical structure of carboxypenicillins highlighting the negatively charged carboxy group on the penicillin nucleus and their mechanism of inhibiting peptidoglycan cross-linking via PBPs

### Specific Drugs in the Class

#### 1. [[Carbenicillin]]
* **Antimicrobial Spectrum:** It was the first antipseudomonal penicillin introduced. It exhibits specific activity against ***Pseudomonas aeruginosa*** and indole-positive ***Proteus*** species. 
* **Limitations in Spectrum:** It is relatively less active against ***[[Enteric Fever|Salmonella]]***, ***[[Escherichia coli]]***, and ***Enterobacter***. Furthermore, ***[[Klebsiella]]*** species and Gram-positive cocci are entirely unaffected by it. 
* **Formulation:** Often administered as **Carbenicillin indanyl sodium**.
  * This is an indanyl ester of carbenicillin that is acid-stable, making it suitable for oral administration.
  * After absorption from the gastrointestinal tract, the ester linkage is rapidly hydrolyzed to release active **carbenicillin**.
* **Clinical Utility:** Due to its rapid renal excretion and high concentration in the urine, its only primary clinical use is for the management of **[[Treatment of Urinary Tract Infections|urinary tract infections]]** (UTIs) caused by susceptible *Proteus* species and *Pseudomonas aeruginosa*.
* **Current Status:** Its overall clinical utility has significantly declined due to the emergence of less sensitive and resistant strains of *Pseudomonas*.

#### 2. [[Ticarcillin]]
* **Antimicrobial Spectrum:** A semisynthetic penicillin that is significantly more active than **carbenicillin** against ***Pseudomonas aeruginosa***, although it remains less active than **[[piperacillin]]** (a ureidopenicillin). 
* **Formulation:** Frequently co-formulated with **[[clavulanic acid]]** (a **beta-lactamase inhibitor**) to form **Ticarcillin-clavulanate**. 
  * The addition of **clavulanic acid** protects the antibiotic from degradation by beta-lactamase enzymes.
  * It extends the spectrum of activity to include other Gram-negative aerobic and anaerobic organisms, prominently including ***Stenotrophomonas maltophilia***.
* **Clinical Utility:** Historically utilized for treating **intra-abdominal infections** and **urinary tract infections**. 
* **Current Status:** The manufacture of **ticarcillin** alone and in combination with clavulanate has been discontinued in the United States.

### Summary Comparison Table

| Feature | Carbenicillin | Ticarcillin |
| :--- | :--- | :--- |
| **Administration Route** | Oral (as **Carbenicillin indanyl sodium**) | Parenteral (IV/IM) |
| **Efficacy vs *P. aeruginosa*** | Active, but widespread resistance has emerged | More active than Carbenicillin |
| **Common Combinations** | Used as a single agent | Combined with **Clavulanic acid** |
| **Primary Indications** | **Urinary tract infections** | **Intra-abdominal infections**, **Urinary tract infections** |
| **Notable Coverages** | *Pseudomonas aeruginosa*, Indole-positive *Proteus* | Includes *Stenotrophomonas maltophilia* (when combined with clavulanate) |
| **Current Clinical Status** | Utility highly declined | Discontinued in the US |

***

**Mnemonic to remember target organisms for Carboxypenicillins:**
**"Carboxy Pens Protect the Prostate"**
* **P** = *Pseudomonas aeruginosa*
* **P** = *Proteus* (indole-positive)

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
