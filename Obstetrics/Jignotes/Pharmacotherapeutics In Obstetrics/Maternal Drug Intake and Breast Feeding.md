---
status: pending
tags: []
subject: Obstetrics
topic: Pharmacotherapeutics In Obstetrics
up: 247
---

# Maternal Drug Intake and Breast Feeding

### General Principles of Medication During Lactation

Most drugs taken by the mother appear in the [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]]. Fortunately, the drug level present in the breast-fed infant ranges from only 0.001% to 5% of the therapeutic doses. In the vast majority of cases, the infant tolerates the drug without any [[Folate#Toxicity|toxicity]]. 

### Factors Governing Drug Passage into Breast Milk

The transfer of pharmacological agents into breast milk depends on several maternal and physiological characteristics:
*   **Lipid solubility**: Non-ionized, low molecular weight, and lipid-soluble compounds are most easily excreted through breast milk.
*   **Tissue pH**.
*   **Drug concentration** in the maternal blood.
*   **Duration of exposure time** to the specific medication.

> [!warning] Diagram Alert
> flowchart showing the pharmacokinetic pathways and factors that govern the transfer of a maternal drug from the maternal bloodstream into the breast milk and subsequently into the infant's systemic circulation

### Guidelines for Prescribing Medication During Lactation

When considering [[Dermatomyositis#Pharmacotherapy|pharmacotherapy]] for a lactating mother, the following principles must be strictly adhered to:
1.  The benefits of the medication must significantly outweigh the potential risks to the neonate.
2.  Select drugs that are most widely tested, well-documented, and possess a short half-life.
3.  Continuously monitor the infant for any adverse signs during the course of the maternal therapy.

### Absolute Contraindications

Very few drugs are absolutely contraindicated during breastfeeding. High doses of anti-epileptic drugs, anti-thyroid drugs, or antipsychotic drugs are generally restricted.

**Mnemonic to remember absolutely contraindicated drugs:**
Remember to avoid ***A CRAP*** drug during lactation!
*   **A** – Anticancer drugs / Cytotoxic agents (e.g., [[Methotrexate]] accumulates in neonatal tissues and interferes with neonatal cellular metabolism)
*   **C** – [[Chloramphenicol]]
*   **R** – Radioactive materials
*   **A** – [[Atropine]]
*   **P** – Phenyl butazone

### Maternal Medications and Their Effects on Lactation and the Neonate

| Maternal Medication | Effects on Lactation and the Neonate |
| :--- | :--- |
| **Combined oral contraceptive pill** | Causes suppression of [[Physiology of Lactation\|lactation]]. |
| **[[Bromocriptine]]** | Causes suppression of lactation. |
| **Ergot derivatives** | Induces vomiting, [[Epidemiology & control of acute diarrheal disease\|diarrhea]], and convulsions in infants. |
| **Progesterone-only pill** | Ideal for the breastfeeding mother; safe and does not suppress milk supply. |
| **[[Metronidazole]]** *(single dose regimen)* | No adverse effects reported, but temporary cessation of lactation (12–24 hours) is advised. |
| **Anti-thyroid drugs & [[Radioactive iodine]]** | Can cause[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]], goitre, and [[agranulocytosis]] in the infant. |
| **Warfarin** | Safe in therapeutic doses; requires prophylactic [[Vitamin K]] to be given to the infant. |
| **Cytotoxic agents** | High risk of immune suppression in the neonate. |
| **[[Lithium]]** | Induces lethargy, [[Lower Motor Neurons\|hypotonia]], and lithium toxicity. |
| **Narcotics, [[sedatives]], & [[anticonvulsants]]** | Causes [[sedation]] combined with a poor sucking reflex. |
| **[[Antibacterials that Cause misreading of m-RNA\|Tetracycline]]** | Leads to tooth staining and delayed bone growth. |
| **Corticosteroids** | Safe with no significant effect up to a maternal dose of 40 mg daily. |
| **[[Heparin]]** | Safe; does not cross into breast milk. |
| **[[Acyclovir]]** | Safe; not known to be harmful. |

### Special Clinical Scenarios in the Breastfeeding Mother

#### Contraception During Lactation
*   The first contraceptive of choice in a lactating mother is the **progesterone-only pill** (often called the mini-pill), progesterone implant, or DMPA injection. 
*   Intrauterine contraceptive devices (IUCDs) can also be safely utilized. 

#### Exposure to Radioactive Isotopes for Diagnosis
*   Consultation with a nuclear medicine specialist is strictly recommended before performing any diagnostic study utilizing isotopes. 
*   The goal is to use a radionuclide with the shortest excretion time. 
*   The mother should pump her breasts *before* the study and freeze the breast milk to feed the infant. 
*   *After* the study, she must actively pump to maintain milk production but must **discard all milk** produced during the period of active radioactivity (ranging from 15 hours up to 2 weeks, depending on the isotope). 
*   *Warning*: Radioactive iodine actively concentrates and persists in the [[thyroid gland]].

#### HIV Infection and Mastitis
*   In resource-poor countries where breastfeeding is not strictly contraindicated in women infected with the [[human immunodeficiency virus]] (HIV), special care must be taken if mastitis or a breast abscess develops.
*   Feeding from the infected breast must be completely stopped during the infection because HIV RNA levels significantly increase in the affected breast milk. These levels typically return to baseline once the [[Chronic Suppurative Otitis Media Atticoantral#Symptoms|symptoms]] resolve.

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
