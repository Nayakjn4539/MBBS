---
status: pending
tags: []
subject: Pediatrics
topic: Diseases Of Gastro-Intestinal System And Liver
up: 266
---

# Chronic abdominal pain

### Chronic (Recurrent) Abdominal Pain in Childhood

Chronic abdominal pain, often referred to as recurrent abdominal pain, is a very common presenting symptom in pediatric practice, affecting up to 10% of children. While the majority of cases do not have a serious underlying organic disease, these patients require careful evaluation to allay fears, improve quality of life, and rule out treatable conditions.

#### Classification
Recurrent abdominal pain is broadly categorized into two main groups:
*   **Non-organic / Functional Pain**: Often labeled as non-specific abdominal pain (NSAP), functional abdominal pain, or sensitive bowels. 
*   **Organic Pain**: Pain resulting from a defined anatomical, infectious, inflammatory, or metabolic abnormality.

#### Etiology and Differential Diagnosis

**Non-Organic (Functional) Causes**
*   **Stress and Anxiety**: Many recurrent abdominal pains are stress-related, triggered by common pediatric stressors such as noisy classrooms, arguments with friends, or school bullying. 
*   **Disordered Motility**: There may be disordered gastrointestinal motility or an altered perception of normal motility in these children.
*   **Progression**: About half of these non-specific pains settle within a few months, but a proportion of children will go on to develop typical features of [[irritable bowel syndrome]].

**Organic Causes**
Organic causes must be considered and ruled out based on associated clinical features. 

| Cause / Category | Key Clinical Features |
| :--- | :--- |
| **Renal or ureteric disease** | Pain experienced laterally or posteriorly (flank); may be associated with dysuria, pyuria, or [[hematuria]]. |
| **[[Gastritis]] or gastro-oesophageal reflux** | Epigastric or chest pain; related to food intake. |
| **Peptic ulceration** | Night pain; waking the child from sleep. |
| **Spinal or back problems** | Lateral pain; signs over the spine such as tenderness or limited movement. |
| **Liver or gall bladder disease** | Right hypochondrial pain; associated with [[jaundice]]. |
| **[[Constipation]]** | Commonly presents with constipation rather than isolated pain; pain improves after bowels are opened; fecal masses may be palpable. |
| **Gynecological problems** | Suprapubic or iliac fossa pain; periodic pain (monthly) often preceding the onset of the first menstrual period ([[menarche]]). |
| **Abdominal migraine** | Acute attacks of midline pain, often accompanied by pallor, vomiting, headache, and photophobia. |
| **[[Inflammatory bowel disease]]** | Diarrhea (often bloody), weight loss, growth failure, or systemic signs. |

#### Clinical Evaluation: History
Taking a detailed history is the most important step in differentiating functional pain from organic disease. Key questions should include:
*   **Pattern and Duration**: What is the duration of each attack?
*   **Impact on Daily Life**: Is the child ever sent home from school due to the pain? Does it interfere with games, play activities, or household chores?
*   **Sleep Interruption**: Does the pain ever wake the child at night? (Night waking is a major red flag that strongly implies an organic cause).
*   **Relationship to Triggers**: Is the pain related to food, stress, or medication?
*   **Site and Radiation**: Is the pain central, colicky, or constant?
*   **Associated Symptoms**: Ask about appetite, weight loss, vomiting, alteration of bowel habits, and dysuria. 
*   **Psychosocial History**: Inquire about the child's temperament (often more anxious than peers) and potential stressors like bullying.

#### Clinical Evaluation: Physical Examination
A complete physical examination is mandatory, not only focusing on the abdomen.
*   **General Assessment**: Assess the child's growth parameters (height and weight), nutritional status, and signs of puberty. Look for signs of pallor or jaundice.
*   **Abdominal Palpation**: Gently examine the abdomen for localized tenderness, rebound tenderness, guarding, or palpable masses (commonly feces in the left iliac fossa).
*   **Other Systems**: Examine the hernial orifices, genitalia, and the spine to rule out referred pain.
*   *Note*: In children with non-specific abdominal pain, there are usually no abnormal signs on physical examination.

*Mnemonic for Red Flags in Chronic Abdominal Pain:*
**WAKE UP**
**W**eight loss or poor growth
**A**bnormal physical exam (e.g., organomegaly, localized tenderness)
**K**eeps waking the child at night (highly suggestive of organic disease)
**E**xtra-intestinal symptoms (fever, rash, joint pain, jaundice)
**U**rinary symptoms or **U**lcers (mouth) / GI bleeding
**P**ain that is strictly localized away from the umbilicus (e.g., right upper or lower quadrant)

> [!warning] Diagram Alert
> Flowchart detailing the stepwise clinical approach to chronic/recurrent abdominal pain, separating organic red flags from functional criteria, and guiding investigations

#### Investigations
Many children with classical functional pain, no worrying features in the history, and a normal examination do not require any investigations. If an organic cause is suspected, tailored investigations may include:
*   **Urinalysis**: To check for pus cells, bacteria, or red blood cells indicative of urinary tract infection or renal calculus.
*   **Radiology**: Plain abdominal X-rays can reveal a fecalith, calcified mesenteric glands, or a renal calculus. Barium meal or enema may reveal polyps, peptic ulceration, or malrotation.
*   **Blood tests**: Complete blood count, ESR, CRP, and liver function tests if inflammatory, infectious, or hepatobiliary disease is suspected.

#### Management
*   **Reassurance and Education**: For non-organic pain, careful history, examination, and subsequent reassurance are often sufficient. Parents and the child must be reassured that there is no serious underlying organic disease.
*   **Symptomatic Relief**: Pains may respond to simple remedies like [[paracetamol]] or applying a hot-water bottle.
*   **Psychosocial Support**: Address any identified environmental stresses. Acknowledge that the pain is real to the child but explain the connection between stress and bodily symptoms.
*   **Symptomatic treatment**: Treat contributing factors like constipation, which should always be eliminated as a cause in these cases.

#### Specific Syndrome: Abdominal Migraine
Abdominal migraine is a distinct entity within the spectrum of recurrent abdominal pain.
*   **Clinical Presentation**: Characterized by recurrent attacks of acute, midline abdominal pain.
*   **Associated Features**: Attacks are typically accompanied by vomiting, nausea, headache, photophobia, and pallor.
*   **Course**: There are symptom-free intervals lasting weeks to months between episodes.
*   **Family History**: There is frequently a positive family history of [[migraine]].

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
