---
status: pending
tags: []
subject: Psychiatry
topic: Child And Adolescent Psychiatry
up: 196
---

# Dysgraphia

# Dysgraphia (Specific Learning Disorder with Impairment in Written Expression)

**Dysgraphia** is a neurodevelopmental disorder characterized by an impairment in written expression, encompassing poor spelling, errors in grammar and punctuation, and poor handwriting. While historically considered a reading disorder (often termed *spelling dyslexia*), it is now widely recognized that significant impairment in written expression can occur entirely on its own. 

Written expression is often considered the most complex acquired skill because it requires a child to simultaneously convey an understanding of language, organize thoughts, and execute fine motor skills.

### Clinical Features and Presentation
Youths with this impairment struggle immensely with spelling words and expressing their thoughts in accordance with age-appropriate grammatical norms. Their academic performance and everyday writing tasks fall significantly below the expected level for their age and education. 

*Mnemonic to remember the core features of Dysgraphia:* **W-R-I-T-E**
*   **W**ord errors (Spelling): Spelling mistakes are incredibly common and are typically *phonetic* errors (e.g., spelling "believe" as "beleeve" or "phone" as "fone"). 
*   **R**eluctance & Refusal: Patients often develop a strong reluctance to go to school and flatly refuse to complete assigned written homework due to intense frustration.
*   **I**llegible handwriting: The formation of letters is often illegible, containing inverted letters, or a random mixture of capital and lowercase letters within a single word.
*   **T**ense & Grammar mistakes: Children frequently make simple grammatical errors, use incorrect verb tenses, place words in the wrong order, and forget to use basic punctuation like capitalizing the first letter of a sentence or adding a period at the end. 
*   **E**xpression deficits (Organization): Poor paragraph organization is a hallmark; written stories often completely lack critical organizational elements such as "who," "where," and "when," leading to a primitive and unclear plot.

### Neuroanatomy and Brain Hemisphere Localization
Brain injuries or localized damage can produce distinctly different presentations of dysgraphia, depending on the affected cerebral hemisphere.

| Brain Hemisphere | Type of Dysgraphia | Associated Features in Brain Lesions |
| :--- | :--- | :--- |
| **Left Hemisphere** | *Aphasic Dysgraphia* | • Accompanied by primary language impairments (aphasia) <br> • Associated with right-left disorientation <br> • Often co-occurs with number alexia (dyscalculia) and finger agnosia |
| **Right Hemisphere** | *Spatial / Neglect Dysgraphia* | • Accompanied by visuospatial deficits <br> • Patient may neglect one side of the page when writing <br> • Associated with spatial dyscalculia and dressing apraxia |

### Etiology and Risk Factors
*   **Genetic Factors:** There is a significant genetic contribution; most youths with impaired written expression have first-degree relatives with similar learning difficulties.
*   **Language-Based Deficits:** The underlying etiology is likely similar to reading disorders, rooted in a deficiency in using language components related to letter sounds. 
*   **Combined Effects:** According to one hypothesis, severe impairment in written expression may result from the combined neurobiological effects of a language disorder and a reading disorder acting together.

### Comorbidities
Dysgraphia rarely travels alone. Children with impaired writing abilities are significantly more likely to have comorbid psychiatric and neurodevelopmental conditions compared to the general population.
1.  **Other Specific Learning Disorders:** Reading (dyslexia) and mathematics (dyscalculia) disorders frequently coexist. 
2.  **ADHD:** Attention-Deficit/Hyperactivity Disorder occurs with much higher frequency in children with writing disabilities; limited attention spans and high distractibility make the complex task of writing extremely arduous.
3.  **Language Disorders:** Difficulty understanding grammatical rules and finding words directly impacts writing.
4.  **Developmental Coordination Disorder:** Underlying fine motor clumsiness often exacerbates the poor handwriting seen in dysgraphia.
5.  **Depression and Anxiety:** The constant struggle and failure often lead to a persistent sense of incompetence, shame, social skills difficulties, and eventually depressive disorders or school avoidance.

### Diagnosis and Assessment
The diagnosis is established when writing performance is markedly below the expected production for the child's age, and this must be confirmed by an individually administered, standardized test. 

*   **Standardized Expressive Writing Tests:** Tools such as the Test of Written Language (*TOWL*), the Diagnostic Evaluation of Writing Skills (*DEWS*), and the Test of Early Written Language (*TEWL*) are commonly used.
*   **Intelligence Testing:** A standardized intelligence test, such as the Wechsler Intelligence Scale for Children (WISC), must be administered to determine overall intellectual capacity and effectively rule out global intellectual disability.
*   **Sensory Screening:** It is also mandatory to evaluate and rule out underlying impaired vision or hearing.

### Course, Prognosis, and Treatment
*   **Course:** While severe cases may become apparent by the 2nd grade (age 7), milder cases often remain hidden until the 5th grade (age 10) or later when vocabulary and abstract expression demands increase. 
*   **Prognosis:** The prognosis depends heavily on the severity of the disorder, the age at which remedial intervention begins, and the presence of secondary emotional/behavioral problems. Without intervention, symptoms routinely persist into young adulthood.
*   **Remedial Education:** The cornerstone of treatment involves direct practice in spelling and sentence writing, alongside a rigid review of grammatical rules. Intensive, continuous, and individually tailored one-on-one expressive and creative writing therapy yields the most favorable outcomes.
*   **Psychiatric Support:** Associated emotional and behavioral problems (such as depression, low self-esteem, or ADHD) must be given prompt psychiatric treatment and parental counseling to sustain the patient's motivation for academic remediation.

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
