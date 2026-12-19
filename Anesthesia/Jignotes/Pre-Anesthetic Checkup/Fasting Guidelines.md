---
status: pending
tags: []
subject: Anesthesia
topic: Pre-Anesthetic Checkup
up: 6
---

# Fasting Guidelines

# Pre-Anesthetic Checkup: Fasting Guidelines (NPO Guidelines)

The primary goal of preoperative fasting, historically known as *Nil Per Os* (NPO) after midnight, is to empty the stomach of its contents to minimize the risk of regurgitation and catastrophic pulmonary aspiration during the induction of anesthesia. Aspiration of highly acidic gastric contents (traditionally defined as volume > 25 mL or 0.4 mL/kg, and pH < 2.5) can lead to severe aspiration pneumonitis, chemical injury, and respiratory failure.

### The Universal ASA Fasting Guidelines 
Modern American Society of Anesthesiologists (ASA) guidelines have shifted away from the archaic "NPO after midnight" rule, recognizing that prolonged fasting causes dehydration, hypoglycemia, and patient discomfort without actually reducing aspiration risk. 

*Mnemonic:* **The 2-4-6-8 Rule of Fasting**
To ace your exams and daily clinical practice, simply remember **2-4-6-8**: **2** Clear, **4** Breast, **6** Light, **8** Heavy!

| Ingested Material | Minimum Fasting Period | Examples & Clinical Explanations |
| :--- | :--- | :--- |
| **Clear Liquids** | **2 hours** | • Water, fruit juices without pulp, clear tea, black coffee (no milk/dairy), carbonated beverages, and sports drinks. <br> • *Explanation:* Clear liquids empty from the stomach extremely rapidly. Fasting for just 2 hours is entirely safe for healthy patients. |
| **Breast Milk** | **4 hours** | • Unfortified human breast milk. <br> • *Explanation:* Breast milk digests faster than formula but slower than clear liquids due to its fat and protein content. |
| **Non-Human Milk & Infant Formula** | **6 hours** | • Cow's milk, goat's milk, soy milk, and standard infant formulas. <br> • *Explanation:* Non-human milk behaves like a solid in the stomach because the proteins curdle upon contact with gastric acid, significantly delaying emptying. |
| **Light Meal** | **6 hours** | • Toast, clear liquids, and non-alcoholic beverages without heavy fats. <br> • *Explanation:* A light, easily digestible meal clears the stomach reliably within 6 hours. |
| **Heavy/Solid Meal** | **8 hours** (or more) | • Fried foods, fatty foods, heavy meats, or alcohol. <br> • *Explanation:* Fats drastically slow down gastric motility and emptying time. Patients who ingest a heavy meal must wait a minimum of 8 hours. |

### The ERAS Protocol: Carbohydrate Loading
In modern Enhanced Recovery After Surgery (ERAS) protocols, the traditional mindset of starvation has been completely overhauled. 
*   **The Problem with Fasting:** Prolonged starvation induces a neuroendocrine stress response that creates an acute state of insulin resistance, promotes tissue catabolism, and causes dehydration.
*   **The ERAS Solution:** Patients are actively encouraged to drink a clear carbohydrate-rich beverage (like maltodextrin drinks) up to **2 hours** before the induction of anesthesia. 
*   **Benefits:** This modern practice shifts the body from a fasting/catabolic state to a fed/anabolic state. It attenuates postoperative insulin resistance, preserves muscle function, maintains hydration, and reduces the incidence of postoperative nausea and vomiting (PONV).

### Fasting in Special Patient Populations

**1. Pediatric Patients**
Children are highly susceptible to dehydration and hypoglycemia (due to inadequate glycogen stores and a high metabolic rate). 
*   The ASA strictly adheres to the 2-4-6 rule for children. 
*   *Note on Global Trends:* While the ASA guidelines recommend 2 hours for clear liquids, multiple global pediatric anesthesia societies (e.g., in Europe, Australia, and New Zealand) now endorse a more liberal fasting time of just **1 hour** for clear fluids before elective procedures to further prevent distress and dehydration.

**2. Obstetric Patients (Pregnancy)**
*   **Always a Full Stomach:** Regardless of their actual fasting time, pregnant women (beyond 18-20 weeks gestation) are *always* considered to have a full stomach. Progesterone relaxes the lower esophageal sphincter (LES), and the gravid uterus displaces the stomach upwards, altering the gastroesophageal angle. 
*   **Guidelines:** For an elective cesarean section, the minimum fasting period is 6 hours for a light meal and 8 hours for a heavy meal. During uncomplicated labor, small amounts of clear liquids are generally permitted.

**3. Critically Ill & ICU Patients (Enteral Feeding)**
*   Patients on nasogastric (NG) or percutaneous feeding tubes have traditionally been kept NPO for 6-8 hours prior to surgery. 
*   **Modern Shift:** Discontinuing total enteral nutrition disrupts insulin regimens and glucose control. Current guidelines recommend a "short duration NPO" approach. Enteral feeding can often be continued until transport to the operating room if the feeding tube is placed *post-pyloric* (jejunal). If the feeding tube is gastric, the stomach is simply suctioned empty prior to transport. Standard 6-8 hour fasting is still required if the surgery involves the airway (e.g., tracheostomy).

**4. Emergency and Trauma Patients**
*   Trauma patients or those requiring emergent surgery are automatically presumed to have a full stomach regardless of their last meal. Gastric emptying stops at the exact moment of trauma due to pain, stress, and sympathetic discharge. 
*   **Management:** Do not wait for fasting times. Secure the airway immediately using a **Rapid Sequence Induction (RSI)** with the application of cricoid pressure (Sellick's maneuver) and a cuffed endotracheal tube.

### Medical Prophylaxis for the "Full Stomach"
If a patient has a condition that inherently delays gastric emptying or decreases LES tone, strict fasting alone is not enough to prevent aspiration. These patients require pharmacological aspiration prophylaxis.

| Patient Risk Factors for Aspiration | Prophylactic Agents Used Preoperatively |
| :--- | :--- |
| • **Diabetes Mellitus:** Diabetic gastroparesis (autonomic neuropathy slows the gut). <br> • **Morbid Obesity:** Increased intra-abdominal pressure and frequent hiatus hernias. <br> • **Pregnancy:** Hormonal and mechanical changes. <br> • **GERD:** Incompetent lower esophageal sphincter. <br> • **Acute Abdomen/Obstruction:** Physical blockage of the bowel. | • **Non-Particulate Antacids:** Sodium citrate (0.3 M, 15–30 mL orally) given 30 mins before induction to rapidly neutralize existing stomach acid (raise pH > 2.5). <br> • **H2-Receptor Antagonists:** Ranitidine or Famotidine to decrease the secretion and volume of *new* gastric acid. <br> • **Proton Pump Inhibitors:** Omeprazole to block acid production. <br> • **Prokinetics:** Metoclopramide (10 mg IV) to accelerate gastric emptying and increase LES tone. |

*Note: Anticholinergics like atropine or glycopyrrolate are used to decrease salivary secretions but theoretically relax the lower esophageal sphincter, so they are not primarily used for aspiration prophylaxis.*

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
