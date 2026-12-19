---
status: pending
tags: []
subject: Psychiatry
topic: Psychological Therapies And Assessments
up: 252
---

# Tests of IQ

# Tests of IQ (Intelligence Quotient)

**Definition and Core Concepts**
*Intelligence* is defined as the ability to think logically, act rationally, and deal effectively with the environment. In psychiatric and clinical settings, an Intelligence Quotient (IQ) is a fundamental metric used to gauge a patient's general intellectual functioning. 

The classic formulation for determining IQ is:
*IQ = (Mental Age / Chronological Age) x 100*.

**Clinical Significance and Grading of IQ**
The classification of IQ helps in determining the presence and severity of Intellectual Developmental Disorder (IDD), formerly and still occasionally referred to as mental retardation. The diagnosis requires both an IQ deficit and significant impairment in adaptive behaviors (social, personal, occupational, and interpersonal life).

| Classification Level | IQ Range | Clinical Features and Adaptive Functioning |
|---|---|---|
| **Normal / Average** | > 90 | • Normal intellectual and adaptive functioning. <br> • Expected academic and occupational success. |
| **Borderline** | 70 to 89 | • Slow learners who require more-than-average direction. <br> • Poor attention, concentration, and organizational skills. <br> • Uneven academic achievement and practical performance. |
| **Mild IDD** | 50 to 70 | • Represents about 85 percent of persons with intellectual disabilities. <br> • Can learn academic skills up to approximately a sixth-grade level by late adolescence. <br> • Can usually live independently with appropriate support and raise their own families. |
| **Moderate IDD** | 35 to 50 | • Needs support to meet age-related expectations in learning academic skills like reading, writing, and arithmetic. <br> • Requires ongoing guidance and assistance when under unusual social or economic stress. |
| **Severe IDD** | 20 to 35 | • Poor motor development and absent or markedly delayed speech in early life. <br> • Capable of learning elementary personal health care but requires constant help and supervision. |
| **Profound IDD** | < 20 | • Comprehension and use of language is limited to understanding very basic commands. <br> • Severely restricted in mobility, often incontinent, and wholly dependent on caregivers for basic needs. |

### Worldwide Standardized Tests of Intelligence
To accurately assess intelligence, clinicians utilize individually administered, standardized tests tailored to the patient's age and cultural background.

*Wechsler Intelligence Scales*
Considered the traditional gold standard in intellectual assessment, these tests provide comprehensive verbal, performance, and full-scale IQ scores.
1. **WAIS (Wechsler Adult Intelligence Scale):** Utilized for older adolescents and adults aged 16 to 89 years.
2. **WISC (Wechsler Intelligence Scale for Children):** Specifically designed for children and adolescents aged 6 to 16 years.
3. **WPPSI (Wechsler Preschool and Primary Scale of Intelligence):** Used for early childhood assessment, covering ages 3 to 7 years.

*Other Prominent Global Scales*
* **Stanford-Binet Intelligence Scale (4th Edition):** Suitable for ages 2 to 23 years. It relies heavily on pictures and objects for very young children and verbal performance for older individuals, generating both a mental age score and an IQ.
* **Kaufman Assessment Battery for Children (K-ABC):** Designed for ages 2.5 to 12.5 years, this test is well-grounded in neuropsychology and assesses sequential and simultaneous cognitive processing.
* **Kaufman Adolescent and Adult Intelligence Test (KAIT):** Designed for ages 11 to 85+ years, it utilizes separate crystallized and fluid intelligence scales.
* **Peabody Picture Vocabulary Test (PPVT-III):** Used for ages 4 to adult, it specifically measures receptive vocabulary acquisition.

### Performance-Based and Culture-Specific Tests 
In diverse populations, especially those with high illiteracy rates, tests that do not rely heavily on reading, writing, or standard education are crucial.

| Test Name | Target Population | Key Characteristics and Explanations |
|---|---|---|
| **Bhatia's Battery of Performance Tests** | Illiterate subjects / Adults in India | • A pure performance-based battery of tests. <br> • Circumvents language barriers, making it highly effective in rural or uneducated populations. |
| **Seguin Form Board Test** | Children < 10 years (Primarily 3-6 years) | • Assesses intelligence and basic motor speed by having the child arrange geometric shapes into a corresponding board. |
| **Raven's Progressive Matrices** | Illiterate population / Any age | • Comes in coloured, standard, and advanced formats. <br> • Activities require absolutely no reading or writing. <br> • Utilizes pattern recognition with progressively increasing difficulty to test abstract reasoning and spatial visualization. <br> • Can be easily administered to both individuals and groups. |
| **Binet-Kamat Test (BKT)** | Indian school-aged children | • An Indian adaptation of the classic Binet-Simon test, culturally adjusted for language, experiences, and local context. |

### Mnemonic to Remember Key Intelligence Tests
To recall the most important tests of intelligence for exams, use the mnemonic: **We See Bright Ravens Flying By**
* **We**: **We**chsler Scales (WAIS, WISC, WPPSI)
* **See**: **S**eguin Form Board Test
* **Bright**: **B**hatia's Battery
* **Ravens**: **R**aven's Progressive Matrices
* **Flying**: **F**ourth Edition Stanford-Binet
* **By**: **B**inet-Kamat Test

### Factors Influencing IQ Test Results
A patient's performance on an IQ test is not entirely static. The intelligence quotient can be influenced by multiple biopsychosocial factors that psychiatrists must account for during testing:
* **Psychiatric Illness:** Severe mental illnesses, such as early-onset schizophrenia or severe depression, can artificially lower scores due to cognitive slowing, thought blocking, or a lack of attention.
* **Emotional State and Anxiety:** High anxiety levels during testing can severely impair attention and working memory, leading to an inaccurate representation of true intellectual capacity.
* **Motivation and Effort:** Poor effort or task avoidance—sometimes seen in borderline intellectual functioning, oppositional behavior, or malingering—can drastically skew results and create a false floor effect.
* **Cultural and Environmental Milieu:** A deprived, neglectful environment may decrease IQ over time, whereas intensively enriched environments can progressively increase it. Tests must always be normed for the individual's sociocultural background and native language to prevent invalid and culturally biased scores.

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
