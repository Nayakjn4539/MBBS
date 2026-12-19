---
status: pending
tags: []
subject: Pediatrics
topic: Nutrition
up: 76
---

# Home Management of Uncomplicated SAM

### Prerequisites for Home Management
Children suffering from [[severe acute malnutrition]] (SAM) can be safely managed in an outpatient setting or at their homes if they present with uncomplicated SAM. The criteria for this include a good appetite (passing the appetite test), absence of severe bipedal edema, and no severe medical complications. 

Successful home management is dependent on the following conditions being met:
* The [[family]] must be fully counseled and actively engaged in the treatment process.
* Community health workers and peer counselors must be involved to provide necessary support to the caregivers.
* There must be a reliable supply of adequate home food or therapeutic food.
* Periodic monitoring of the child's physical growth and medical condition must be assured.

### Nutritional Therapy
The core component of home management is nutritional rehabilitation using high-energy, nutrient-dense foods.
* **Caloric Requirement:** The diet must provide approximately 175 kcal/kg body weight/day.
* **Feeding Frequency:** The child should be offered small, frequent meals, ideally 6 to 8 times a day.
* **Diet Type:** Initially, energy-dense catch-up diets (100 kcal/100 mL) or ready-to-use therapeutic food (RUTF) can be provided. Once rapid weight gain is achieved, the diet should transition to nutritious home foods prepared from locally available cereals, pulses, sugar, vegetable oil, [[milk]], and eggs.
* **Breastfeeding:** For infants and toddlers, breastfeeding must be continued on demand without interruption.
* **Hygiene:** The caregiver must wash hands thoroughly and ensure all utensils used for feeding are clean to prevent gastrointestinal infections.

### Pharmacological Interventions
Every child undergoing SAM treatment at home routinely requires the following medical interventions to combat underlying infections and deficiencies:
* **Antibiotics:** A 5-day course of oral [[Amoxicillin]] is routinely administered.
* **Vitamin A:** A mega dose of [[Vitamin A]] (e.g., 100,000 IU) is administered if there are clinical signs of [[Vitamin A deficiency is related to many ocular & extra ocular manifestations|vitamin A deficiency]], such as [[xerophthalmia]], Bitot’s spots, or keratomalacia.
* **Deworming:** A single dose of [[Albendazole]] (400 mg) is given to children older than 1 year of age.
* **Vaccination:** The child should receive all due vaccines as per the national [[immunization schedule]]. 

### Sensory Stimulation and Emotional Support
* The child must be provided with tender loving care in a cheerful, stimulating environment to reverse the apathy associated with malnutrition.
* Caregivers should actively engage the child in structured play therapy, physical activity, laughter, and interactive storytelling.

### Supervision and Monitoring
Optimum management of uncomplicated SAM requires close facilitation, supervision, and guidance by health workers such as an Accredited Social Health Activist ([[Accredited Social Health Activist|ASHA]]), Auxiliary Nurse Midwife ([[Levels of Health Care|ANM]]), or Anganwadi worker (AWW).
* **Home Visits:** Health workers should conduct home visits daily during the initial phase, and subsequently reduce the frequency to twice a week.
* **Monitoring Parameters:** The child should be assessed weekly for clinical signs of recovery and [[Assesment of Physical Growth#Anthropometric Parameters|anthropometric parameters]], including [[Obesity\|body weight]], height, mid-upper arm circumference (MUAC), resolution of [[edema]], and [[Definition and Classification of Anemia|anemia]].
* **Follow-up:** Complete nutritional rehabilitation typically takes 3 to 5 months; after the completion of the home treatment, regular follow-up at the Anganwadi center or health clinic is strictly advised.

> [!warning] Diagram Alert
> Flowchart outlining the step-by-step approach to the home management of uncomplicated severe acute malnutrition (SAM) including appetite testing, nutritional therapy, drug administration, and follow-up schedule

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
