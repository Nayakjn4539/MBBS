---
status: pending
tags: []
subject: Pediatrics
topic: Poisoning, Injuries And Acute Accidents
up: 555
---

# Lead Poisoninig

### Lead Poisoning

[[Lead poisoning]] is one of the most common and devastating diseases resulting from chronic exposure to an environmental toxin. Children, particularly those under 6 years of age, are especially vulnerable due to their developing nervous systems and a higher propensity for oral exploratory behaviors.

#### Etiology and Sources of Exposure
Lead is usually ingested or inhaled in small quantities over a long period, leading to insidious manifestations. 
*   **Environmental & Household Sources**: Lead-containing paint (especially in old houses), lead water pipes, contaminated soil, battery recycling, mining, smelting, and automobile exhaust (historically).
*   **Child-Specific Behaviors**: [[Pica]] (ingestion of non-nutritive substances like soil or paint flakes) is a highly valuable clue and strong predisposing factor. 
*   **Miscellaneous Sources**: Swallowed yellow crayons, lead crystal glassware, ceramic glazes, ammunition, and traditional medicines.
*   **Cosmetics**: Surma, a cosmetic applied to the eyelids of infants/children by some mothers, contains lead sulphide. Absorption occurs via the tear duct or when children rub their eyes and lick their fingers.

#### Pathophysiology and Systemic Effects
Lead binds to sulfhydryl groups, inhibiting intracellular enzyme systems (especially in the heme synthesis pathway) and causing widespread cellular injury.

*   **Neurological**: Causes cerebral oedema and direct neuronal damage, resulting in impaired cognitive and motor development. 
*   **Hematological**: Inhibits heme synthesis, leading to microcytic hypochromic anaemia and the accumulation of free erythrocyte protoporphyrin.
*   **Renal**: Causes renal tubular damage, manifesting as aminoaciduria and [[glycosuria]].

#### Clinical Manifestations
The presentation of lead poisoning is often gradual and multi-systemic.

*   **Gastrointestinal / General**: Lethargy, anorexia, recurrent abdominal pain, vomiting, and constipation or diarrhea. A characteristic dark line may appear along the gums.
*   **Hematological**: Severe pallor due to anemia.
*   **Neurological (Chronic)**: Insomnia, headache, behavioral disturbances, learning disabilities, and delays in fine and gross motor development.
*   **Neuromuscular**: Peripheral neuropathy is uncommon in young children but may manifest as paralysis of the dorsiflexors, causing wrist drop or foot drop.
*   **Lead encephalopathy**: A dreaded and life-threatening complication that can develop rapidly or after prolonged mild illness. Presents with convulsions, papilloedema, widening of cranial sutures, and a "cracked-pot" sound on skull percussion.
*   **Other Effects**: Renal hypertension, toxicity to the immune and reproductive systems. Exposure during pregnancy can cause miscarriage, stillbirth, premature birth, and low birth weight.

> **Mnemonic for Lead Poisoning Manifestations:**
> **L E A D**
> **L** - **L**ead lines (bones/gums), **L**ethargy
> **E** - **E**ncephalopathy, **E**rythrocyte basophilic stippling
> **A** - **A**bdominal pain, **A**nemia (microcytic hypochromic)
> **D** - **D**rop (wrist/foot), **D**evelopmental delays

#### Investigations and Diagnosis
The diagnosis is established through a combination of blood tests, urinalysis, and radiology.

*   **Blood Tests**:
    *   **Blood lead level (BLL)**: The definitive diagnostic test. BLL > 5 µg/dL (0.24 µmol/L) is considered toxic and warrants intervention.
    *   **Hematology**: Complete blood count reveals microcytic hypochromic anaemia. Peripheral smear characteristically shows basophilic stippling of red blood cells.
    *   **Biochemistry**: Elevated levels of free erythrocyte protoporphyrin, serum uric acid, and liver transaminases.
*   **Urine Evaluation**: Reveals coproporphyrinuria, renal glycosuria, and aminoaciduria indicating tubular damage.
*   **Cerebrospinal Fluid (CSF)**: In cases of encephalopathy, CSF shows raised intracranial pressure and elevated protein.
*   **Radiological Findings**:
    *   **Long Bones**: Radiographs of the knees/wrists may show dense transverse bands of provisional calcification at the metaphyses, known as lead lines. 
    *   **Abdomen**: May reveal radio-opaque foreign bodies in the bowel lumen (suggestive of recent ingestion/pica).
    *   **Skull**: Separation of sutures secondary to raised intracranial pressure from encephalopathy.

> [!warning] Diagram Alert
> Flowchart detailing the stepwise diagnostic and management approach based on varying ranges of blood lead levels (BLL) from <5 µg/dL to >70 µg/dL

#### Management and Treatment
The primary goal of management is the immediate cessation of exposure, dietary modification, and medical enhancement of lead excretion.

##### 1. Environmental and Dietary Measures
*   **Source Removal**: Immediately remove the child from all sources of lead exposure (e.g., peeling paint, contaminated water).
*   **Dietary Modification**: Provide a diet rich in [[calcium]], [[phosphorus]], zinc, and [[vitamin D]]. This encourages the deposition of circulating lead into the bones (lowering blood levels) and competes with lead for gastrointestinal absorption.
*   **Behavioral**: Modify the child's behavior to restrict hand-to-mouth activity.

##### 2. Chelation Therapy
Chelating agents contain sulfhydryl groups that bind free lead in the bloodstream, forming a stable, non-toxic complex that is excreted via the kidneys or liver. Treatment modality depends strictly on the measured BLL.

| Blood Lead Level (BLL) | Clinical Scenario | Management Strategy |
| :--- | :--- | :--- |
| **5 – 44 µg/dL** | Asymptomatic / Mild | Source removal, close monitoring, nutritional support (Calcium, Iron, Zinc). Re-test periodically. |
| **45 – 69 µg/dL** | Moderate to Severe Toxicity | Initiate chelation therapy. Oral agents are preferred: **[[Succimer]]** or **[[D-penicillamine]]** (20 mg/kg/day for 7 days). |
| **≥ 70 µg/dL** | Medical Emergency / Lead encephalopathy | Immediate hospitalization. Parenteral dual chelation therapy: **[[Dimercaprol]]** (BAL) + **edetate calcium disodium** (CaEDTA). |

##### 3. Management of Lead encephalopathy
*   This is a critical emergency requiring intensive care.
*   **Parenteral Chelation**: Give continuous or divided intravenous doses of CaEDTA at 80 mg/kg/day (0.4 mL/kg/day) for 5–7 days, often added to a 5% dextrose infusion. A second course may be required 1-10 days later if BLL remains critically elevated.
*   **Cerebral Edema Control**: The risk of brain herniation is high. Treat concurrently with [[Mannitol]] (20% solution at 2.5 g/kg IV) and intravenous [[Dexamethasone]] (1 mg/kg/day in four divided doses).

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
