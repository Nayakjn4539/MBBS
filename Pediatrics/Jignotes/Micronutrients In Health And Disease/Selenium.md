---
status: pending
tags: []
subject: Pediatrics
topic: Micronutrients In Health And Disease
up: 105
---

# Selenium

#### Physiological Functions

Selenium is an essential `micronutrient and `trace element that plays several critical roles in cellular function and metabolism:

- **Antioxidant Defense**: It is a key constituent of the enzyme `glutathione peroxidase. This enzyme catalyzes the reduction of `fatty acid hydroperoxides and protects tissues from peroxidation and `free radical damage.
- **Membrane Integrity**: By preventing oxidative damage, selenium is important for maintaining the fatty acid integrity of `phospholipid membranes.
- **Thyroid Hormone Metabolism**: It is a critical component of the enzyme type 1 deiodinase, which facilitates the conversion of [[thyroxine]] (T4) to the active [[triiodothyronine]] (T3).
- **Immunomodulation**: It helps maintain a normal `immune function.
- **Potential Protective Roles**: Epidemiological data suggests adequate selenium status may play a role in reducing the incidence of certain `cancers and [[cardiovascular diseases]].

#### Dietary Sources and Absorption

- **Sources**: Found abundantly in whole grains, meat, eggs, `seafood, garlic, and mushrooms. The dietary content heavily depends on the `soil selenium content of the geographic region where the food is grown or raised.
- **Absorption**: The enteral absorption of selenium is improved by the co-ingestion of [[Vitamin C]].

> [!warning] Diagram Alert
> Flowchart illustrating the role of selenium in thyroid hormone metabolism (T4 to T3 conversion via type 1 deiodinase) and antioxidant pathways (Glutathione peroxidase neutralizing free radicals)

#### Selenium Deficiency

Deficiency can be driven by geography (endemic) or iatrogenic/dietary restrictions.

**1. Endemic Deficiency Syndromes**

- **Keshan disease**: An endemic `cardiomyopathy classically reported in regions of China with selenium-depleted soil. It predominantly affects children and women of childbearing age and responds well to `selenium supplementation.
- **Myxoedematous endemic cretinism**: Occurs when profound selenium deficiency coexists with `iodine deficiency, commonly reported in parts of Africa.

**2. Acquired Deficiency (High-Risk Groups)**

- **Total Parenteral Nutrition (TPN)**: Patients receiving long-term TPN without adequate trace element supplementation can develop deficiency.
  - _Clinical manifestations_: Brown hair, whitening of the nails, and `macrocytosis.
- **[[Phenylketonuria]] (PKU)**: Children on highly restricted, low-phenylalanine synthetic diets can develop low plasma selenium levels.
  - _Clinical manifestations_: Poor growth and dry skin.

#### Selenium Toxicity (Selenosis)

The therapeutic window for selenium is very narrow; the margin between an adequate daily intake and a toxic dose is minimal.

- **Clinical Features of Toxicity**:
  - Brittle hair and `brittle nails.
  - `Skin lesions.
  - **Garlic odor on the breath**: A highly characteristic sign caused by the pulmonary expiration of `dimethylselenide.

> **Mnemonic for Selenium Toxicity:**
> **B**ad **G**arlic **S**kin
>
> - **B**rittle hair and nails
> - **G**arlic breath (Dimethylselenide)
> - **S**kin lesions

#### Therapeutic Applications in Pediatrics

- **[[Severe Acute Malnutrition]] (SAM)**: Selenium (often formulated as sodium selenate) is an essential additive in specialized `electrolyte/mineral solutions used during the stabilization and rehabilitation of children suffering from SAM to restore depleted micronutrient reserves.

### Summary Table: Selenium at a Glance

| Feature                   | Description                                            |
| :------------------------ | :----------------------------------------------------- |
| **Enzyme Cofactor**       | `Glutathione peroxidase`, `Type 1 deiodinase`          |
| **Major Endemic Disease** | `Keshan disease` (`cardiomyopathy`)                    |
| **TPN Deficiency Signs**  | Brown hair, white nails, `macrocytosis`                |
| **Toxicity Indicator**    | Garlic breath (`dimethylselenide`), brittle nails/hair |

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
