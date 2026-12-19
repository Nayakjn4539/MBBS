---
status: pending
tags: []
subject: Pediatrics
topic: Diseases Of Gastro-Intestinal System And Liver
up: 268
---

# Oral hydration Therapy

### Principles of Oral Rehydration Therapy (ORT)
[[Oral rehydration therapy]] is the cornerstone for the management of acute diarrhea and dehydration in children. The physiological basis of ORT relies on the following mechanisms:
*   **Glucose-dependent sodium cotransport**: This mechanism remains unaffected in the small intestine during acute diarrheal diseases. The presence of [[glucose]] enhances the absorption of [[sodium]] and water.
*   **[[Potassium]]**: Included to prevent and treat [[hypokalemia]] associated with diarrheal losses.
*   **[[Citrate]]**: Added to correct [[metabolic acidosis]] caused by the loss of bicarbonate in stools.

### Composition of Oral Rehydration Solution (ORS)
The [[World Health Organization#World Health Organization|World Health Organization]] (WHO) previously recommended a standard [[Acute Diarrhoeal Diseases|ORS]], but it has now been replaced by the [[low osmolarity ORS]] to minimize the risk of [[hypernatremia]] and to improve clinical outcomes.

| Components | Conventional ORS (mEq/L) | Low Osmolarity ORS (mEq/L) |
| :--- | :--- | :--- |
| **Sodium** | 90 | 75 |
| **Chloride** | 80 | 65 |
| **Potassium** | 20 | 20 |
| **Citrate** | 10 | 10 |
| **Glucose** | 111 | 75 |
| **Total Osmolarity** | **311** | **245** |

#### Advantages of Low Osmolarity ORS
*   Minimum chance of causing hypernatremia.
*   More effective sodium and water reabsorption.
*   Results in less stool output and less vomiting.
*   Decreases the overall need for intravenous fluids.
*   Can be safely used in children with [[Immunization during illness#Malnutrition|malnutrition]] and is as effective as adult formulations in [[cholera]].

### Specialized Oral Rehydration Solutions
*   **ReSoMal (Rehydration Solution for Malnourished)**: Specifically formulated for dehydration in children with [[severe acute malnutrition]] (SAM). It contains more potassium (40 mmol/L), less sodium (<45 mmol/L), and added [[magnesium]], zinc, and [[copper]]. 
    *   *Alternative preparation*: If commercial ReSoMal is unavailable, modified ORS can be prepared by dissolving one 1-liter sachet of low-osmolarity ORS, 50 g of sugar, and 45 mL of potassium chloride syrup in 2 liters of water.
*   **Cereal-based ORS**: More effective in cholera due to decreased purge rate and the slow release of glucose from starch.
*   **ORS with Micronutrients**: Zinc-fortified ORS decreases the severity of diarrhea and prevents recurrence. Amino acid fortified ORS is hyperosmolar and is mainly helpful in cholera.

### Preparation and Precautions
> [!warning] Diagram Alert
> Steps for preparing and administering oral rehydration solution at home
1.  Wash hands thoroughly with soap and water.
2.  Put 1 Liter of clean, potable water into a clean container (boiling is not required if the water source is safely potable).
3.  Empty the entire contents of the ORS packet into the water and stir until completely dissolved.
4.  **Taste Test**: The solution should not taste saltier than tears.
5.  Fresh solution must be mixed daily; discard any remaining solution from the previous day.
6.  Avoid a high-fiber diet during administration. Administer in small sips or with a spoon.
7.  If the child vomits, wait for 10 minutes before resuming administration, and then give it more slowly.

### Clinical Management Plans using ORT
The WHO classifies dehydration into three categories, with ORT being the primary intervention for the first two.

#### WHO Plan A: No Dehydration (Home Management)
Used for children with diarrhea but no clinical signs of dehydration. The goal is to *prevent* dehydration.
*   **Rule 1: Give extra fluids**: Give as much fluid as the child will take.
    *   *Children < 2 years*: 50–100 mL of ORS after each loose stool.
    *   *Children 2–10 years*: 100–200 mL of ORS after each loose stool.
    *   *Older children/adults*: As much fluid as they want.
*   **Rule 2: Continue feeding**: Continue breastfeeding and offer regular, nutritious food.
*   **Rule 3: Supplemental Zinc**: Give zinc supplements for 10-14 days to reduce severity and recurrence.
*   **Rule 4: When to return**: Educate parents on warning signs (blood in stool, repeated vomiting, poor drinking, fever, or illness worsening).

*Note on Home Available Fluids*: Fluids like lemon water, rice water, soups, dal water, and buttermilk are recommended. Avoid simple sugar solutions, carbonated soft drinks, commercial fruit juices, and caffeinated beverages, as they can exacerbate osmotic diarrhea.

#### WHO Plan B: Some Dehydration (Clinic Management)
Used for children exhibiting two or more signs of some dehydration (restless/irritable, sunken eyes, drinks eagerly/thirsty, skin pinch goes back slowly).
*   Administer ORS over a 4-hour period under medical supervision.
*   **Volume Calculation**: The approximate amount of ORS needed (in mL) is calculated by multiplying the child's weight in kg by 75 (e.g., an 8 kg child needs 600 mL over 4 hours).
*   If the child wants more ORS, provide it. If facial puffiness occurs, stop ORS temporarily.
*   Reassess after 4 hours: If no dehydration remains, shift to **Plan A**. If some dehydration persists, repeat **Plan B**. If it worsens to severe dehydration, shift to **Plan C** (Intravenous fluids).

### When is Oral Rehydration Therapy Ineffective?
ORT should be discontinued and alternative methods (like intravenous rehydration) pursued under the following circumstances:
*   **High purge rate** (stool output exceeding fluid intake)
*   **Persistent vomiting** (unable to retain oral fluids)
*   **[[Paralytic ileus]]** or abdominal distension
*   **[[Hypovolemic shock]]** (Requires immediate IV resuscitation)
*   **Glucose malabsorption** (e.g., worsening diarrhea when ORS is given)
*   Incorrect preparation or administration of the solution.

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
