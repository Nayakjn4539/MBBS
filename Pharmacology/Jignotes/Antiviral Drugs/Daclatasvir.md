---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1113
---

# Daclatasvir

### Overview and Classification
Daclatasvir is a highly effective direct-acting antiviral (DAA) agent utilized exclusively in the treatment of [[Hepatitis C|Hepatitis C virus]] (HCV) infections. It belongs to the specific class of NS5A replication complex inhibitors. Notably, while most other [[NS5A inhibitors]] (like [[ledipasvir]] or ombitasvir) are strictly coformulated with other antiviral drugs, daclatasvir is frequently administered as a standalone pill that is taken in combination regimens.

### Mechanism of Action
* **Target Protein:** Daclatasvir targets NS5A, which is a non-structural viral protein critical for HCV RNA replication and viral assembly.
* **Replication Inhibition:** During a normal viral life cycle, NS5A interacts with the viral protein NS4B to form a complex membranous web. This web serves as the essential structural platform for [[Hepatitis B#Viral Replication|viral replication]]. By inhibiting NS5A, daclatasvir directly halts the formation of this web, thereby disrupting both the replication of the HCV genome and the assembly of new virions.

> [!warning] Diagram Alert
> mechanism of action of NS5A inhibitors blocking the membranous web formation in hepatitis C viral replication

### Pharmacokinetics and Metabolism
* **Metabolism:** Daclatasvir undergoes extensive hepatic metabolism primarily via the CYP3A4 enzymes.
* **Transporter Inhibition:** Like other NS5A inhibitors, it may also exert inhibitory effects on P-glycoprotein (P-gp).

### Drug Interactions and Dosage Adjustments
Because of its heavy reliance on CYP3A4 enzymes for metabolism, the serum concentration of daclatasvir is highly susceptible to concurrent medications that induce or inhibit this enzyme pathway. 

The standard therapeutic dose of daclatasvir is 60 mg. Dosage must be strictly adjusted based on the following interactions:

| Clinical Scenario | Recommended Daclatasvir Dosage | Examples of Interacting Drugs |
| :--- | :--- | :--- |
| **Coadministration with Strong CYP3A4 inhibitors** | **Decrease dose to 30 mg** | Ritonavir-boosted atazanavir, Ritonavir-boosted darunavir, [[Clarithromycin]], [[Itraconazole]], [[Ketoconazole]], Nefazodone, [[Nelfinavir]], [[Posaconazole]], [[Telithromycin]], [[Voriconazole]] |
| **Coadministration with Moderate CYP3A4 inhibitors** | **Standard dose (60 mg)** | [[Ciprofloxacin]], Diltiazem, [[Erythromycin]], [[Fluconazole]], [[Fosamprenavir]], Verapamil |
| **Coadministration with Moderate CYP3A4 inducers** | **Increase dose to 90 mg** | Bosentan, [[Dexamethasone]], [[Efavirenz]], [[Etravirine]], Modafinil, Nafcillin, [[Rifapentine]] |
| **Coadministration with Strong CYP3A4 inducers** | **CONTRAINDICATED** | Rifamycins (e.g., [[Rifampin]]), St. John’s wort, Antiepileptic drugs (e.g., [[Phenytoin]], [[Carbamazepine]]) |

### Mnemonic for NS5A Inhibitors
> **"ASVIR" blocks the Assembly of Virus**
> All NS5A inhibitors end in the suffix **-asvir** (e.g., Daclat**asvir**, Ledip**asvir**, Velpat**asvir**, Ombit**asvir**). 
> *Think:* **A**ssembly & **S**tructural **V**iral **I**nhibitor of **R**eplication -> **ASVIR** -> targets NS5A.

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
