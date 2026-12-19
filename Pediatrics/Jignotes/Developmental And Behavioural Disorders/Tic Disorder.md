---
status: pending
tags: []
subject: Pediatrics
topic: Developmental And Behavioural Disorders
up: 26
---

# Tic Disorder

### Tic Disorders
Tics are abrupt-onset, fast, paroxysmal, non-rhythmic motor manifestations or vocal manifestations. They are often driven by an internal compulsion that older children might describe as feeling "like an itch". 
*   **Epidemiology:** The typical age of onset is between 4 to 6 years, with a peak severity around 10 to 12 years of age. 
*   **Prognosis:** Significant attenuation or resolution of symptoms is usually seen by 18 to 20 years of age. 
*   **Prevalence:** They affect approximately 10–15% of children and have a higher prevalence in boys.
*   **Characteristics:** Tics are temporarily suppressible, exacerbated by stress or anxiety, and classically disappear during sleep. 

#### Classification of Tics
Tics can be broadly classified into simple and complex types, with both having motor and vocal (phonic) components.

| **Type of Tic** | **Motor Tics** | **Vocal Tics** |
| :--- | :--- | :--- |
| **Simple** | Eye blinking, neck jerking, shoulder shrugging. | Throat clearing, sniffing, coughing. |
| **Complex** | Foot tapping, echopraxia (imitating others), copropraxia (obscene gestures). | Words out of context, coprolalia (obscene words), echolalia (repeating heard phrases or words), palilalia (repeating own words or phrases). |

### Tourette Syndrome
Tourette syndrome is a chronic state of motor tics and vocal tics.
*   **Diagnostic Criteria:** It is characterized by the onset of symptoms before 18 years of age, the presence of both motor and vocal tics, and persistence beyond 1 year (including the waning phase).
*   **Progression:** Vocal tics may progress to explosive and sometimes culturally unacceptable utterances. 

#### Comorbidities associated with Tic Disorders
Children presenting with tic disorders and Tourette syndrome frequently have associated neurodevelopmental comorbidities or psychiatric comorbidities:
*   Obsessive compulsive disorder (OCD).
*   [[Attention deficit hyperactivity disorder]] (ADHD).
*   Anxiety and depression.
*   Learning disability.
*   Autism spectrum disorder (ASD).
*   **PANDAS Association:** Tics can occasionally be triggered by a Group B streptococcal infection, presenting as pediatric autoimmune neuropsychiatric disorders associated with streptococcal infection (PANDAS) alongside Sydenham chorea. 

### Differentiating Tics from Stereotypies
It is clinically important to differentiate stereotypies from tics, as they can present with similar vocal and motor manifestations. 

| **Feature** | **Tics** | **Stereotypies** |
| :--- | :--- | :--- |
| **Rhythmicity** | Paroxysmal and non-rhythmic. | Classically rhythmic. |
| **Distractibility** | Suppressible by volition but accompanied by a rising internal urge. | Distractible and easily interrupted. |
| **Evolution** | Evolve temporally (types of tics change over time). | Remain stable over a long time period. |
| **Age of Onset** | Typically 4–6 years. | Early onset (usually before 3 years of age). |
| **Associations** | Associated with [[Attention Deficit Hyperactivity Disorder\|ADHD]] and OCD. | May affect normal children or present alongside neurodevelopmental disorders like autism. |

> [!warning] Diagram Alert
> table or flowchart showing the diagnostic algorithm for differentiating tics from stereotypies, chorea, and other childhood movement disorders

### Management of Tic Disorders
*   **Counseling:** For the vast majority of children, tics are self-limiting, and nothing more than explanation and reassurance to the parents and child is required. 
*   **Behavioral Therapy:** If intervention is needed, behavioral therapy is the essential, first-line component of management. 
*   **Pharmacotherapy:** Medications are reserved for situations where the tics are socially and functionally disabling despite adequate behavioral therapy. 
    *   First-line/mild side-effect profile: Clonidine or guanfacine (least likely to cause harmful long-term side-effects).
    *   Other options: Haloperidol, [[pimozide]], or fluphenazine may be used if the tics are highly bothersome.

> **Mnemonic for Pharmacotherapy in Severe Tics:**
> **C**hildren **H**ave **P**laying **F**reedom! 
> (**C**lonidine, **H**aloperidol, **P**imozide, **F**luphenazine)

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
