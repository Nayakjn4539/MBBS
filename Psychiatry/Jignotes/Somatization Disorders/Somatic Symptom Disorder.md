---
status: pending
tags: []
subject: Psychiatry
topic: Somatization Disorders
up: 75
---

# Somatic Symptom Disorder

# Somatic Symptom Disorder (SSD)

Somatic Symptom Disorder (SSD) represents a significant paradigm shift in psychiatric nosology. The defining characteristic of SSD is the presence of one or more persistent somatic (physical) symptoms accompanied by excessive, disproportionate thoughts, feelings, and behaviors related to these symptoms. 

In a major departure from previous diagnostic manuals (which utilized the term *Somatization Disorder*), the somatic symptoms in DSM-5 **do not need to be medically unexplained**. The clinical focus is no longer on the absence of a medical explanation, but rather on the patient's abnormal, maladaptive psychological and behavioral response to their physical distress.

### DSM-5 Diagnostic Criteria
To formally diagnose SSD, the following criteria must be met:

*   **Criterion A:** One or more somatic symptoms that are distressing or result in significant disruption of daily life. *(Note: A single severe symptom, such as pain, is sufficient)*.
*   **Criterion B:** Excessive thoughts, feelings, or behaviors related to the somatic symptoms or associated health concerns, manifested by **at least one** of the following:
    1.  Disproportionate and persistent thoughts about the seriousness of one's symptoms.
    2.  Persistently high level of anxiety about health or symptoms.
    3.  Excessive time and energy devoted to these symptoms or health concerns.
*   **Criterion C:** Although any one somatic symptom may not be continuously present, the state of being symptomatic is persistent (typically lasting **more than 6 months**).

**Diagnostic Specifiers**:
*   **With predominant pain:** Previously known as *Pain Disorder*, used when the primary somatic complaint is pain.
*   **Persistent:** Characterized by severe symptoms, marked impairment, and a duration exceeding 6 months.
*   **Current Severity:**
    *   *Mild:* Only 1 symptom from Criterion B is fulfilled.
    *   *Moderate:* 2 or more symptoms from Criterion B are fulfilled.
    *   *Severe:* 2 or more symptoms from Criterion B are fulfilled, plus there are multiple somatic complaints (or one very severe somatic symptom).

### Clinical Features and Presentation
Patients with SSD genuinely experience their physical symptoms; they are not faking them. Their suffering is authentic, leading to marked impairment in health status and quality of life.

*   **High Medical Utilization:** Patients typically present to primary care or medical specialists rather than psychiatrists. They have a prolonged involvement with the medical system, frequent doctor shopping, and demand numerous investigations.
*   **Catastrophization:** They tend to appraise normal bodily sensations as unduly threatening or harmful, assuming the worst about their health.
*   **Iatrogenic Risk:** Because of their persistent requests for medical investigations, they are at high risk for unnecessary diagnostic tests, invasive surgeries, and medication side effects.
*   **Associated Psychiatric Symptoms:** High rates of comorbid major depressive disorder and anxiety disorders are present. Depressive symptoms in this population increase the risk of suicide.

### Etiology (The Biopsychosocial Model)
The development of SSD is multifactorial, best understood through a biopsychosocial lens:
*   **Biological Factors:** Genetic vulnerabilities, heightened sensitivity to pain, and abnormal proprioceptive acuity. Functional brain imaging suggests differences in sensory processing and abnormal functional connectivity in brain networks regulating bodily functions.
*   **Psychological Factors:** 
    *   *Alexithymia:* An inability to process and label emotions, leading to distress being channeled and expressed as physical symptoms.
    *   *Cognitive Distortions:* Selective information processing that catastrophizes normal somatic sensations.
*   **Social & Environmental Factors:** Early childhood adversity (trauma, physical or sexual abuse, neglect). Learned behaviors, such as gaining attention through illness (assuming the *sick role*) or living in cultural settings that stigmatize psychological suffering but validate physical complaints.

### Epidemiology and Prognosis
*   **Prevalence:** Estimated at 5% to 7% in the general adult population.
*   **Demographics:** Significantly more common in females than in males. Often associated with lower socioeconomic status and fewer years of education.
*   **Course:** Usually chronic, episodic, and fluctuating. Exacerbations are strongly tied to psychosocial stressors.
*   **Good Prognostic Factors:** Sudden onset, high socioeconomic status, absence of personality disorders, and treatment-responsive comorbid anxiety or depression.

### Differential Diagnosis
Distinguishing SSD from other conditions at the crossroads of medicine and psychiatry is a highly testable topic.

| Diagnosis | Key Distinguishing Features | Intentionality |
|---|---|---|
| **Somatic Symptom Disorder** | Presence of significant somatic symptoms <br> • Excessive anxiety, thoughts, and time devoted to the physical symptoms | Unconscious <br> *(Authentic suffering)* |
| **Illness Anxiety Disorder** | Minimal to no physical symptoms <br> • Preoccupation with *having or acquiring* a serious disease (formerly Hypochondriasis) | Unconscious |
| **Conversion Disorder** | Neurological symptoms (motor or sensory, e.g., paralysis, blindness) <br> • Symptoms are clinically *incompatible* with known neurological pathophysiology | Unconscious |
| **Factitious Disorder** | Intentional falsification of symptoms <br> • Primary motivation is to assume the *sick role* for sympathy/care <br> • No obvious external rewards | Conscious fabrication <br> Unconscious motivation |
| **Malingering** | Intentional fabrication of symptoms <br> • Primary motivation is *secondary gain* (e.g., money, avoiding jail, securing drugs) | Conscious fabrication <br> Conscious motivation |

### Management and Treatment
The management of SSD is notoriously challenging and requires a paradigm shift for the clinician. The primary goal is **management, not cure**.

**Mnemonic for SSD Management: CARE**
*   **C** - **C**ognitive Behavioral Therapy (CBT)
*   **A** - **A**void unnecessary interventions
*   **R** - **R**egularly scheduled visits
*   **E** - **E**mpathy and one single physician

**1. General Medical Management (The CARE approach):**
*   **Single Primary Care Physician:** The patient should have one primary clinician to coordinate care, preventing "doctor shopping" and conflicting medical advice.
*   **Regularly Scheduled Appointments:** Schedule brief, regular visits (e.g., once a month) that are *not* contingent on symptom exacerbation. This reduces the patient's need to develop new symptoms to secure medical attention.
*   **Avoid Unnecessary Interventions:** Limit specialist referrals, invasive diagnostic procedures, and unnecessary surgeries unless there are clear, objective medical indications.
*   **Validate and Reassure (Empathy):** Acknowledge that the patient's pain and suffering are real. Never tell the patient "it is all in your head". Adopt a "caring" rather than "curing" attitude.

**2. Psychotherapy:**
*   **Cognitive Behavioral Therapy (CBT):** This is the best-validated, first-line psychological treatment for SSD. CBT helps the patient identify catastrophic thoughts regarding their health, reduces health-related anxiety, and gradually increases their physical activities and social functioning through behavioral modification.

**3. Pharmacotherapy:**
*   Psychotropic medications have a very limited role in treating the somatic symptoms themselves.
*   Medications (such as SSRIs, SNRIs, or TCAs) are indicated primarily to treat well-delineated, **comorbid psychiatric conditions** like Major Depressive Disorder or Generalized Anxiety Disorder. 
*   Certain SNRIs (like duloxetine) or TCAs (like amitriptyline) may be helpful if the SSD presentation is specified *with predominant pain*.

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
