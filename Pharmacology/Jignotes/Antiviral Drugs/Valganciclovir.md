---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1091
---

# Valganciclovir

**Valganciclovir** is a potent antiviral drug specifically utilized for the management of [[cytomegalovirus]] (CMV) infections. It is formulated as an ester prodrug of [[Valganciclovir|ganciclovir]] to overcome the poor oral bioavailability associated with the parent compound. 

#### Pharmacokinetics and Drug Chemistry
* **Prodrug Conversion:** Ganciclovir has very low oral bioavailability (<10%), which largely limits its utility as a systemic oral therapy. Valganciclovir was designed to be better absorbed orally and is rapidly converted to active ganciclovir within the body. 
* **Distribution & Half-Life:** The plasma half-life of ganciclovir is 2 to 4 hours, but the active triphosphate form accumulates inside CMV infected cells where it has a prolonged intracellular half-life of over 24 hours.
* **Excretion:** Both the drug and its active metabolite are mostly excreted unchanged in the urine, necessitating careful dosage monitoring and reduction in patients with renal impairment.

#### Mechanism of Action
Valganciclovir acts as a nucleoside analogue that targets and inhibits viral DNA polymerase.
1. Once converted to ganciclovir, it enters the host cell.
2. It is initially phosphorylated by a virus-specific viral phosphokinase to form a monophosphate nucleotide.
3. Host cellular kinases then further phosphorylate it into the active triphosphate nucleotide.
4. This active triphosphate metabolite preferentially inhibits viral DNA polymerase and competitively inhibits the incorporation of standard nucleotides, effectively resulting in DNA chain termination and preventing viral replication.

> [!warning] Diagram Alert
> flowchart showing the conversion of valganciclovir to ganciclovir and its subsequent intracellular phosphorylation to inhibit viral DNA polymerase

#### Clinical Indications
Because of its high systemic toxicity, the use of valganciclovir is heavily restricted to severe infections in highly susceptible populations.
* **Target Pathogen:** Predominantly active against cytomegalovirus (CMV), although its active form, ganciclovir, also possesses broad activity against other herpesviruses like [[Herpes simplex virus]], [[Varicella-zoster virus]], and [[Epstein-Barr virus]].
* **Primary Uses:** Prophylaxis and treatment of severe CMV infections.
  * CMV retinitis (early intervention can prevent blindness).
  * CMV pneumonia.
  * CMV colitis.
* **Target Populations:** Restricted to immunocompromised patients, notably those with [[AIDS]] or organ transplant recipients.
* **Dosage:** Typically administered orally at 900 mg/day.

#### Adverse Effects
The clinical utility of valganciclovir is significantly limited by its severe toxicity profile. The active triphosphate form can negatively affect host precursor cells, particularly those in the bone marrow.

| System/Category | Specific Adverse Effects |
| :--- | :--- |
| **Hematologic** | Severe bone marrow depression, leading to profound [[neutropenia]] and [[Definition and Classification of Anemia\|anemia]]. |
| **Gastrointestinal** | Multiple GI disturbances including vomiting and nausea. |
| **Central Nervous System** | Fever and neuropsychiatric disturbances. |
| **Dermatologic** | Skin rash. |
| **Special Warnings** | Highly teratogenic and carcinogenic; carries a strict boxed warning regarding its use in pregnancy. |

#### Resistance Mechanisms
Prolonged use in immunocompromised hosts often leads to the selection of resistant viral strains. 
* **Mechanism:** Cytomegalovirus develops resistance primarily through mutations in the viral phosphokinase gene (leading to critically lower levels of the active ganciclovir triphosphate) and/or mutations in the viral DNA polymerase gene.

#### Mnemonic to Remember Valganciclovir Properties
**"VAL-CMV"**
* **V** - **V**ery high oral absorption (Prodrug of ganciclovir)
* **A** - **A**dverse effects: **A**nemia / Aplastic bone marrow depression
* **L** - **L**ong intracellular half-life (>24 hours)
* **C** - **C**arcinogenic and teratogenic / **C**ytomegalovirus target
* **M** - **M**utational resistance (in viral phosphokinase or DNA polymerase)
* **V** - **V**iral DNA polymerase inhibitor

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
