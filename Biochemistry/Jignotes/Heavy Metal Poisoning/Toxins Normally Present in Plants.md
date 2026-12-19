---
status: pending
tags: []
subject: Biochemistry
topic: Heavy Metal Poisoning
up: 709
---
# Toxins Normally Present in Plants

Certain food stuffs and plants consumed by humans naturally contain toxic compounds. These toxins can cause severe biochemical and clinical manifestations depending on the amount ingested and the individual's underlying metabolic state.

#### 1. Neurotoxins: Lathyrism
Excessive consumption of the pulse *Lathyrus sativus* (Kesari dal) leads to a crippling neurological disease known as [[lathyrism]].
*   **Toxic Agent:** The neurotoxin is beta-oxalylaminoalanine (BOAA).
*   **Pathogenesis:** BOAA damages [[upper motor neurons]] and inhibits the enzyme lysyl oxidase, which is essential for the cross-linking of [[Alveolar-Capillary Membrane|collagen]] and elastin.
*   **Clinical Features:** Exaggerated knee jerk, ankle clonus, scissor gait, and severe spastic [[paralysis]] of the lower limbs.
*   **Prevention:** Thoroughly cooking the dal and decanting the supernatant water 2-3 times removes the water-soluble toxins.

**Table: Toxic Factors in Various Lathyrus and Vicia Species**
| Plant Species | Chemical Nature of Toxic Factor |
| :--- | :--- |
| *Lathyrus sativus* | beta-oxalylaminoalanine (BOAA) |
| *Lathyrus odoratus* | gamma-glutamyl-beta-amino-propionitrile |
| *Lathyrus latifolius* & *L. sylvestris* | alpha-gamma-diaminobutyric acid |
| *Vicia sativa* | beta-cyanoalanine |

> **Mnemonic:** To remember lathyrism features, think **SPASM**: **S**cissor gait, **P**aralysis, **A**nkle clonus, **S**pasticity, **M**otor neuron damage.

#### 2. Favism
Ingestion of uncooked broad beans (*Vicia faba*) or inhalation of its plant pollen can trigger favism in susceptible individuals.
*   **Toxic Agent:** A toxic glycoside known as vicin.
*   **Pathogenesis:** The toxin induces massive [[oxidative stress]]. In individuals with an underlying [[glucose-6-phosphate dehydrogenase deficiency]] (G6PD deficiency), the inability to regenerate [[NADPH]] prevents the neutralization of [[reactive oxygen species]].
*   **Clinical Features:** Acute hemolytic anemia, [[jaundice]], and hemoglobinuria.
*   **Prevention:** Cooking and decanting the water minimizes the toxicity of the beans.

#### 3. Ackee Fruit Poisoning (Jamaican Vomiting Sickness)
Consumption of the raw, unripe fruit of the Ackee tree (common in Jamaica and West Africa) causes this highly fatal metabolic emergency.
*   **Toxic Agent:** Hypoglycin (Hypoglycin A), an unusual toxic amino acid.
*   **Pathogenesis:** Hypoglycin potently inhibits medium-chain acyl-CoA dehydrogenase (MCAD) and short-chain acyl-CoA dehydrogenase. This halts the [[beta-oxidation]] of [[fatty acids]], starving the body of ATP and acetyl-CoA needed for [[gluconeogenesis]].
*   **Clinical Features:** Severe fasting [[Hypoglycemia in neonate|hypoglycemia]], sudden onset of vomiting, convulsions, [[coma]], and death. Patients will excrete medium- and short-chain mono- and dicarboxylic acids in their urine (dicarboxylic aciduria).

> [!warning] Diagram Alert
> Flowchart depicting the mechanism of Jamaican vomiting sickness from hypoglycin ingestion to beta-oxidation inhibition, ATP depletion, blocked gluconeogenesis, and severe hypoglycemia

#### 4. Cyanogenic Glycosides
Found natively in certain cereals (e.g., sorghum), legumes (lima beans), and tubers (such as tapioca and cassava).
*   **Pathogenesis:** When ingested raw, these glycosides undergo hydrolysis in the gut, releasing highly toxic [[hydrocyanic acid]] (cyanide).
*   **Clinical Features:** Causes acute cellular hypoxia by inhibiting cytochrome oxidase in the [[electron transport chain]]. Manifests strongly as acute fatty degeneration of liver, potentially leading to a fatal outcome. 

#### 5. Goitrogens
Foods belonging to the *Brassicaceae* family (cabbage, mustard seeds), as well as cassava, maize, millet, sweet potatoes, and bamboo shoots, contain compounds with goitrogenic properties.
*   **Toxic Agents:** Thio-oxazolidone derivatives and thiocyanates.
*   **Pathogenesis:** These agents actively interfere with iodine uptake or the utilization of iodine by the [[thyroid gland]].
*   **Clinical Features:** Hypothyroidism and the development of a [[goiter]].

#### 6. Pressor Amines
Certain foods like plantains, bananas, and aged cheese contain high amounts of biologically active amines.
*   **Toxic Agents:** [[Histamine]], tyramine, tryptamine, and [[serotonin]].
*   **Pathogenesis:** Under normal circumstances, these pressor amines are safely catabolized in the gut and liver by the enzyme [[Monoamine Oxidase Inhibitors|monoamine oxidase]] (MAO). 
*   **Clinical Risk:** If a patient is on monoamine oxidase inhibitors (MAOIs) for psychiatric conditions, ingestion of these foods leads to severe, life-threatening [[Systemic hypertension|hypertension]] and headaches.

> **Mnemonic:** For pressor amine foods and toxins think **HTTP**: **H**istamine, **T**yramine, **T**ryptamine, **P**ressor amines (Serotonin).

#### 7. Mushroom Alkaloids
Certain wild mushrooms (e.g., *Amanita* species) contain highly lethal toxins.
*   **Toxic Agents:** Poisonous alkaloids such as muscarine.
*   **Clinical Features:** Small quantities trigger severe nausea, vomiting, and diarrhea. Large doses cause rapid, acute hepatic necrosis resulting in death.

#### 8. Antivitamins
Several plants and raw food products contain specific compounds that destroy, bind, or inhibit the absorption of essential vitamins, causing corresponding vitamin deficiencies:

**Table: Antivitamins Found in Foods**
| Food Source | Antivitamin Agent | Target Vitamin Affected | Consequence |
| :--- | :--- | :--- | :--- |
| Orange peel (marmalade) | Citral | [[Vitamin A]] | Inhibits Vitamin A activity |
| Linseed oil | Linetin | [[Vitamin B6\|Pyridoxine]] (Vitamin B6) | Interferes with utilization |
| Blackberries & Red cabbage | Thiaminase | [[Vitamin B1\|Thiamine]] (Vitamin B1) | Destroys Vitamin B1 |
| Raw egg whites | Avidin | [[Vitamin B7\|Biotin]] (Vitamin B7) | Prevents biotin absorption |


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
