---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 861
---

# National Diarrhoeal Disease Control Programme

### Principles of Diarrhoea Management

Under the National Diarrhoeal Disease Control Programme, the primary objective is to reduce morbidity and mortality due to [[acute diarrhoeal diseases]], especially in children. The core pillars of management are:

1. **Prevention of dehydration**: Utilizing home-available fluids as soon as [[diarrhoea]] starts.
2. **Treatment of dehydration**: Using [[Acute Diarrhoeal Diseases\|Oral Rehydration Salts]] (ORS) for mild-to-moderate cases and intravenous fluids for severe dehydration.
3. **Continued feeding**: To prevent [[Immunization during illness#Malnutrition|malnutrition]] and ensure adequate caloric intake.
4. **[[National Diarrhoeal Disease Control Programme#Zinc Supplementation|Zinc supplementation]]**: To reduce the duration and severity of the current episode and prevent future episodes.

### Oral Rehydration Therapy (ORT)

The absolute cornerstone of the programme is [[Oral Rehydration Therapy]]. It utilizes the intact sodium-glucose cotransport mechanism in the [[intestinal mucosa]], which remains functional even during secretory diarrhoea (like [[cholera]]).

#### Mechanism of Action of ORS
* The absorption of [[sodium]] is tightly coupled with [[glucose]] transport in the small intestine via the SGLT-1 transporter.
* This cotransport creates an osmotic gradient that drives the passive absorption of water and other [[Normal maintenance fluid and electrolyte requirements|electrolytes]].
* Adding glucose enhances sodium absorption, which in turn significantly increases water absorption from the gut lumen.

#### Evolution of ORS Formulation
* **Standard WHO ORS (1984)**: Provided 90 mmol/L of sodium and 111 mmol/L of glucose with a total osmolarity of 311 mOsm/L. It was highly effective in treating dehydration but occasionally caused [[hypernatremia]] and failed to reduce the total stool volume.
* **[[Low Osmolarity ORS]] (2002)**: The [[World Health Organization#World Health Organization|World Health Organization]] and [[UNICEF]] introduced a revised formula with reduced sodium (75 mEq/L) and glucose (75 mmol/L), yielding a total osmolarity of 245 mOsm/L. 
    * *Benefits:* Reduces stool output, decreases the incidence of vomiting, and lowers the need for unscheduled intravenous therapy.

**Table: Composition of Low Osmolarity ORS**

| Component | Concentration (mmol/L) | Grams per Litre of Water |
| :--- | :--- | :--- |
| Sodium chloride | 75 (Na+) | 2.6 |
| Glucose, anhydrous | 75 | 13.5 |
| Potassium chloride | 20 (K+) | 1.5 |
| Trisodium citrate | 10 (Citrate) | 2.9 |
| **Total Osmolarity** | **245 mOsm/L** | **20.5 g/L** |

*Mnemonic for ORS components:* **S**alty **G**lucose **P**otions **C**ure **D**ehydration (Sodium, Glucose, [[Potassium]], [[Citrate]], Dehydration).

### Zinc Supplementation

[[Zinc]] is a crucial trace element for the structural integrity of the intestinal mucosa and overall immune function. Under the national guidelines, zinc supplementation is mandated alongside ORS.

* **Mechanism**: Restores mucosal barrier function, enhances enterocyte enzyme activity, promotes tissue regeneration, and boosts [[cellular immunity]].
* **Dosage**:
  * *Infants < 6 months*: 10 mg/day for 14 days.
  * *Children > 6 months*: 20 mg/day for 14 days.
* **Clinical Benefit**: Decreases the duration and severity of the current diarrhoeal episode and prevents recurrences for the subsequent 2-3 months.

*Mnemonic for Zinc duration:* **"Two weeks of Zinc breaks the diarrhoea link!"**

### Role of Pharmacotherapy in Diarrhoea

Routine use of antidiarrhoeal drugs is strictly discouraged in the pediatric age group under the national programme. Their use is limited to specific clinical scenarios, mostly in adults.

#### 1. Antimotility Agents
These drugs decrease bowel motility, allowing more time for fluid absorption. 
* **[[Loperamide]]**: An opioid analog that does not cross the Blood-Brain Barrier. It is highly effective but contraindicated in children (due to the risk of [[paralytic ileus]] and toxic megacolon) and in cases of invasive diarrhoea or [[inflammatory bowel disease]].
* **[[Diphenoxylate]]**: Structurally related to meperidine; it is combined with [[atropine]] in commercial preparations to discourage abuse.

#### 2. Antisecretory Agents
* **[[Racecadotril]]**: A prodrug converted to thiorphan, an enkephalinase inhibitor. It prevents the degradation of endogenous enkephalins, reducing intestinal hypersecretion without affecting gastrointestinal motility. It is considered safer than loperamide for acute secretory diarrhoeas.
* **[[Bismuth subsalicylate]]**: Decreases prostaglandin synthesis in the intestinal mucosa, reducing chloride secretion. It is particularly useful in traveller's diarrhoea.

#### 3. Antimicrobials
Antibiotics are generally not recommended for routine acute watery diarrhoea (which is mostly viral, e.g., Rotavirus). They are strictly reserved for:
* **Dysentery**: Indicated by visible blood in the stool (e.g., [[Shigella]], [[Entamoeba histolytica]]).
* **Cholera**: Severe [[Vibrio cholerae]] infection with profound dehydration (e.g., using [[Antibacterials that Cause misreading of m-RNA|Tetracycline]] or Macrolides).
* **[[Giardiasis]]** or **[[Amoebiasis]]**: Treated with [[Metronidazole]] or [[Nitazoxanide]].

> [!warning] Diagram Alert
> flowchart showing the step by step management algorithm for acute diarrhoea highlighting fluid replacement zinc administration and criteria for antibiotic use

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
