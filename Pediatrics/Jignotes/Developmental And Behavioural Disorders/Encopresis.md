---
status: pending
tags: []
subject: Pediatrics
topic: Developmental And Behavioural Disorders
up: 39
---

# Encopresis

### Definition
Encopresis is defined as the repeated involuntary or intentional passage of feces in inappropriate places (such as clothing) beyond an age when normal bowel control should have been achieved, which is typically after the age of 4 years. It occurs without an underlying physical or organic disease causing it, though it is very frequently associated with severe [[constipation]] and a megarectum. It is noted to be much more common in boys than in girls.

### Classification
Encopresis is broadly categorized based on the presence of constipation, the chronicity of the symptom, and behavioral patterns.

#### 1. Based on Bowel Habit
*   **Retentive Encopresis:** This is the most common form and is associated with chronic constipation. It is characterized by overflow incontinence or soiling, where liquid stool leaks around a hard, impacted fecal mass in the rectum. 
*   **Non-Retentive Encopresis:** This type occurs without constipation. It represents a primary behavioral disorder or psychological disorder, which may be associated with a toilet phobia, stress-induced loss of control, or an intentional act to provoke a reaction. Children with this type may defecate in odd places, hide their stools, or smear them.

#### 2. Based on Onset
*   **Primary Encopresis:** The child has never successfully achieved complete bowel control. This is often associated with families that have low expectations, poor motivation, or inconsistent attempts at toilet training.
*   **Secondary Encopresis:** The child develops fecal soiling after a period of established continence lasting at least 6 months. This is typically triggered by significant psychological stressors, intercurrent illnesses, or social difficulties. 

#### 3. Based on Behavioral Patterns (Discontinuous Soiling)
Children who show discontinuous soiling (having previously been trained) often fall into two psychological patterns:
*   **Regressive Soilers:** These children react to stress and anxiety by slipping back in their developmental milestones. They may become clingy, withdrawn, and exhibit toddler-like temper tantrums.
*   **Aggressive Soilers:** This stems from a tense, aggressive toileting environment. The child responds negatively to strict expectations and retains feces (voluntarily or involuntarily), which frequently leads to the development of a megacolon.

### Etiopathogenesis and Clinical Features
*   **Development of Megarectum/Megacolon:** In retentive encopresis, chronic withholding of stool leads to the over-distension of the rectum (megarectum). The bowel becomes flaccid, and the normal sensory urge to defecate is completely lost. Liquid stool then escapes past the hard impacted feces through a stretched anal sphincter, causing involuntary soiling.
*   **Stool Characteristics:** The passed stool is often intermittent, runny, and carries a fusty, acrid smell. At other times, the child may pass extremely large bowel evacuations. 
*   **Psychosocial Impact:** Children who soil are frequently isolated by their peers, face bullying, and suffer from low self-esteem and misery. 

> [!warning] Diagram Alert
> Flowchart illustrating the vicious cycle of withholding stool leading to megarectum, loss of sensation, and subsequent overflow incontinence

### Diagnosis and Evaluation
*   **History:** A detailed history is vital to distinguish between retentive and non-retentive types, establish the age of onset, and identify psychosocial stressors or flawed toilet training.
*   **Physical Examination:** A thorough examination is required to rule out organic causes such as short-segment Hirschsprung's disease, [[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]], or neurological and spinal anomalies. Palpation of the abdomen (often revealing a fecal mass in the left iliac fossa) and a rectal examination are used to detect impacted feces and a dilated rectum. 

### Management
The management of encopresis requires an enthusiastic, supportive, and multidisciplinary approach involving the child, parents, pediatricians, and psychologists. 

**Mnemonic for Encopresis Management:** **CARE**
*   **C**lear the bowel (disimpaction)
*   **A**djust diet and fluids
*   **R**einforce positive behavior
*   **E**motional and psychological support

#### 1. Management of Retentive Encopresis
*   **Disimpaction:** The impacted fecal mass must be dislodged. This is done using osmotic laxatives, stool softeners, and occasionally sodium citrate or phosphate enemas. Rarely, a manual evacuation under general anaesthesia is necessary.
*   **Maintenance Therapy:** Long-term regular use of [[laxatives]] (stimulant and osmotic) is essential to maintain soft, well-formed stools and allow the stretched bowel to recover. Treatment usually needs to continue for at least 2–3 years. 
*   **Dietary Modification:** Implementing a diet rich in fiber and ensuring adequate fluid intake. 

#### 2. Management of Non-Retentive Encopresis
*   **Avoid Routine Laxatives:** If the child passes normal consistency stool at regular intervals without a megacolon, routine laxatives are unhelpful and may impair healthy bowel function.
*   **Behavioral Therapy:** This is the cornerstone of treatment. Behavior modification strategies include setting a regular toileting schedule and using positive reinforcement (e.g., star charts that reward success but do not penalize failure). Punishments and expressing anger should be strictly avoided.
*   **Psychological Support:** Clinical psychology or psychiatric support is invaluable. Play therapy for the child and family therapy can help address underlying toilet phobias, behavioral disorders, and family tensions.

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
