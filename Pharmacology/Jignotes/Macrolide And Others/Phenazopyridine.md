---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 1009
---

# Phenazopyridine

Phenazopyridine is an azo dye that functions as a local analgesic for the [[Pharmacological Actions and Adverse Effects of Direct Agonists of Cholinergics#Urinary Tract|urinary tract]]. While often categorized alongside urinary antiseptics, it lacks antimicrobial properties and is used strictly for symptomatic management.

#### Mechanism of Action
* Exerts a direct, topical anesthetic or soothing effect on the mucosal lining of the urinary tract.
* The exact cellular mechanism by which it relieves pain is currently unknown.
* As the drug is excreted by the kidneys, it concentrates in the urine, directly bathing the inflamed urinary mucosa to provide relief.

#### Therapeutic Uses
* **Symptomatic Relief**: Used to alleviate lower urinary tract symptoms such as pain, burning, urgency, and frequency of urination.
* **Common Indications**: Prescribed for mucosal irritation caused by [[Treatment of Urinary Tract Infections|urinary tract infections]] (UTIs), catheterization, surgical procedures, or endoscopic trauma.
* **Treatment Protocol**: Usually co-administered with an antibacterial agent for the first **1 to 2 days** of a UTI to provide comfort until the antibiotic begins to control and eradicate the underlying infection.

#### Pharmacokinetics
* **Absorption**: Readily absorbed following oral administration.
* **Excretion**: Eliminated rapidly by the kidneys. It is excreted largely unchanged in the urine, which ensures high therapeutic concentrations directly within the urinary tract.

#### Adverse Effects
* **Discoloration of Body Fluids**: Imparts a harmless but potentially alarming **orange-red color** to the urine. It can permanently stain fabrics, underwear, and soft contact lenses (via tears). Patient counseling regarding this visual change is essential.
* **Gastrointestinal Distress**: Nausea, vomiting, and stomach cramps. This can be minimized by taking the medication with or immediately after meals.
* **Neurological**: Headache and dizziness.
* **Rare/Severe Toxicities**: Occur mostly with high doses, prolonged use, or in patients with impaired clearance:
  * [[Methemoglobinemia|Methemoglobinemia]]
  * [[Auto-immune hemolytic anemia\|Hemolytic anemia]] (particularly in patients with [[glucose-6-phosphate dehydrogenase deficiency]] or G6PD deficiency)
  * Hepatotoxicity
  * Renal toxicity

#### Contraindications
* **[[Acute renal failure|Renal failure]]** or severe renal impairment: Reduced excretion leads to dangerous systemic accumulation and toxicity.
* Severe hepatic disease.
* Known G6PD deficiency due to an increased risk of severe drug-induced hemolysis.

*Note: The detailed pharmacological profile of Phenazopyridine is drawn from external medical knowledge as the provided sources only list the drug in the index. You may want to independently verify this information.*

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
