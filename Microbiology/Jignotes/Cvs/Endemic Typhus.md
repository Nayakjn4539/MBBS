---
status: pending
tags: []
subject: Microbiology
topic: Cvs
up: 486
---

# Endemic Typhus

### Etiology and Overview
* **Causative Agent:** Rickettsia typhi (historically known as Rickettsia mooseri).
* **Disease Names:** Endemic typhus, also widely known as Murine typhus.
* **Family:** Belongs to the Typhus group of the Rickettsiaceae family.
* **Microbial Characteristics:** It is an obligate intracellular bacterium, presenting as a Gram-negative pleomorphic coccobacillus.

### Epidemiology and Transmission
* **Primary Reservoir:** Rodents, specifically rats (Rattus rattus and Rattus norvegicus). In some regions (like southern Texas and California), an opossum/cat flea cycle is prominent.
* **Vector:** The rat flea ([[Plague|Xenopsylla cheopis]]) is the principal vector. The cat flea (Ctenocephalides felis) can also transmit the disease.
* **Mode of Transmission:** 
  * Humans acquire the infection primarily through autoinoculation. When the flea feeds, it defecates; scratching the itchy bite site rubs the infected flea feces into the abraded skin.
  * Transmission can also occur via the inhalation of dried flea feces. 
  * It is *not* directly transmitted by the flea bite itself.

> [!warning] Diagram Alert
> Flowchart depicting the transmission cycle of Rickettsia typhi from the rodent reservoir to the human host via the rat flea, highlighting the autoinoculation of infected feces

### Pathogenesis and Cardiovascular System (CVS) Involvement
* **Target Cells:** Once inside the human host, Rickettsia typhi primarily targets and invades the [[Mechanisms maintining Fluidity of Blood|endothelial cells]] lining the [[blood vessels]] (especially the capillaries).
* **Intracellular Replication:** The bacteria multiply within the cytoplasm of the endothelial cells until the host cell undergoes lysis and dies.
* **CVS Complications:** 
  * The destruction of the endothelial lining leads to [[vasculitis]].
  * This triggers the formation of focal thrombi in various organs and the skin.
  * Patients develop small hemorrhages, increased vascular permeability, and marked hemodynamic disturbances.
  * In severe or untreated cases, the vascular disturbances can progress to tissue infarction, [[myocarditis]], and cardiovascular collapse. 

### Clinical Features
* **Incubation Period:** Typically 1 to 2 weeks.
* **Systemic Symptoms:** Patients present with an acute febrile illness characterized by high [[fever]], chills, severe headache, and myalgia.
* **Dermatological Signs:** A maculopapular rash develops in about 80% of the cases. The rash characteristically begins on the trunk and spreads centrifugally to the extremities (unlike the rash of [[Rocky Mountain spotted fever]] which starts on the extremities).

### Laboratory Diagnosis
Due to its obligate intracellular nature, Rickettsia typhi is not routinely cultured in standard media. Diagnosis relies on serology and animal inoculation:

* **Non-Specific Serology:** 
  * Weil-Felix test: A heterophile agglutination test utilizing cross-reacting Proteus antigens. 
  * In Endemic typhus, patient serum shows highly elevated OX19 antibodies (++++), variable OX2 antibodies (+/-), and negative OXK antibodies.
* **Specific Serology:** [[Enzyme-linked immunosorbent assay]] (ELISA), Indirect immunofluorescence test (Indirect IF), and Complement fixation test (CFT) are used to detect specific antibodies.
* **Molecular Methods:** [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) targeting specific rickettsial genes.
* **Animal Inoculation:** Neil-Mooser reaction. Intraperitoneal inoculation of the clinical specimen into male guinea pigs causes marked testicular inflammation, documented as a positive tunica reaction.

| Disease | Causative Agent | Vector | Weil-Felix OX19 | Weil-Felix OX2 | Weil-Felix OXK |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Endemic typhus** | **Rickettsia typhi** | **Flea** | ++++ | +/- | Negative |
| [[Epidemic typhus]] | Rickettsia prowazekii | Louse | ++++ | +/- | Negative |

### Treatment and Prevention
* **Drug of Choice:** [[Doxycycline]] is the highly effective primary treatment. 
* **Alternative Antibiotics:** [[Antibacterials that Cause misreading of m-RNA|Tetracycline]] and [[Chloramphenicol]]. *(Note: [[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin]] is ineffective due to the intracellular nature of the pathogen).*
* **Prevention:** Involves strict rodent control and flea control. Insecticides must be used *before* rodenticides; otherwise, fleas leaving dead rats will seek human hosts.

> **Mnemonic for Endemic Typhus:** 
> **"Flea-bitten RAT"** 
> **R** = Rickettsia typhi
> **A** = Autoinoculation (feces rubbed into bite)
> **T** = Trunk rash (starts on trunk) + Positive Tunica reaction (Neil-Mooser)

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
