---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 607
---

# Irritable Bowel syndrome

*Please note that the detailed clinical information provided below regarding Irritable Bowel Syndrome (IBS) is drawn from outside medical knowledge, as the provided sources only briefly mention the psychosocial factors associated with an irritable colon. You may want to independently verify this external information.*

### **Irritable Bowel Syndrome (IBS)**

**Definition**
A functional gastrointestinal disorder characterized by chronic [[Chronic abdominal pain|abdominal pain]] and altered bowel habits in the absence of any demonstrable organic, structural, or biochemical abnormality.

**Etiology and Pathophysiology**
The exact cause of IBS remains unknown, but it is widely considered a multifactorial disorder:
*   **Psychosocial Factors:** It has been observed that individuals who are unduly sensitive, dependent on others, or unable to express themselves often suffer from an irritable colon. Major life events such as illness or death in the family, divorce, or interpersonal conflicts can trigger or cause exacerbation of symptoms.
*   **Altered Gastrointestinal Motility:** Abnormal myoelectric and motor activity in the colon leading to spasms or altered transit times.
*   **Visceral Hypersensitivity:** A lowered threshold for luminal distension, causing increased pain perception from normal intestinal gas or stool volume.
*   **Post-Infectious IBS:** Symptoms may initially develop following an episode of acute bacterial gastroenteritis or viral enteritis.
*   **Brain-Gut Axis Dysregulation:** Abnormal bidirectional communication between the [[enteric nervous system]] and the [[central nervous system]].

> [!warning] Diagram Alert
> flowchart illustrating the pathophysiology of irritable bowel syndrome including psychosocial stress, visceral hypersensitivity, and altered gut motility

**Clinical Features**
*Mnemonic:* **IBS PAIN**
*   **I**ntermittent symptoms that fluctuate over time
*   **B**loating and excessive flatulence
*   **S**tool changes (ranging from [[Epidemiology & control of acute diarrheal disease|diarrhea]] to [[constipation]], or alternating between both)
*   **P**ain (cramping abdominal pain, typically relieved by defecation)
*   **A**bsence of alarm symptoms (no bleeding, no weight loss)
*   **I**ncomplete evacuation feeling (tenesmus)
*   **N**ormal physical examination 

Symptoms are frequently exacerbated by emotional stress or the ingestion of specific meals.

**Diagnostic Criteria (Rome IV Criteria)**
The diagnosis is primarily clinical and requires recurrent abdominal pain on average at least 1 day per week in the last 3 months, associated with **two or more** of the following criteria:
1.  Related to defecation.
2.  Associated with a change in the frequency of stool.
3.  Associated with a change in the form (appearance) of stool.

**Classification and Subtypes**
| Subtype | Description | Primary Manifestation |
| :--- | :--- | :--- |
| **IBS-C** | IBS with constipation | Hard or lumpy stools in ≥ 25% of bowel movements |
| **IBS-D** | IBS with diarrhea | Loose or watery stools in ≥ 25% of bowel movements |
| **IBS-M** | Mixed IBS | Both hard/lumpy and loose/watery stools each occurring in ≥ 25% of bowel movements |
| **IBS-U** | Unsubtyped IBS | Symptoms are present but insufficient to meet the criteria for the above subtypes |

**Red Flag Symptoms (Alarm Features)**
*The presence of any of these symptoms makes a diagnosis of IBS unlikely and warrants further investigation (e.g., colonoscopy) to rule out [[colorectal cancer]] or [[inflammatory bowel disease]]:*
*   Unintentional weight loss
*   Onset of symptoms at age > 50 years
*   Nocturnal diarrhea that awakens the patient from sleep
*   Family history of colon cancer, inflammatory bowel disease, or [[celiac disease]]
*   Gastrointestinal bleeding (e.g., melena or hematochezia)
*   Palpable abdominal mass or unexplained lymphadenopathy

**Management and Treatment**
*   **Dietary Modifications:**
    *   Implementing a low FODMAP diet (reducing Fermentable Oligosaccharides, Disaccharides, Monosaccharides, and Polyols).
    *   Adequate hydration and soluble fiber supplementation (primarily for IBS-C).
*   **Pharmacological Therapy:**
    *   *For Pain/Spasms:* Antispasmodics (e.g., [[dicyclomine]], hyoscyamine), or low-dose Antidepressant Drugs (which modulate gut pain perception).
    *   *For IBS-D:* Antidiarrheals (e.g., [[loperamide]]) or [[bile acid sequestrants]].
    *   *For IBS-C:* Osmotic laxatives (e.g., polyethylene glycol), or intestinal secretagogues (e.g., [[linaclotide]], [[lubiprostone]]).
*   **Psychological Therapy:**
    *   Addressing the underlying psychosocial stress, since interpersonal conflicts and major life events can exacerbate the condition. Approaches include cognitive behavioral therapy (CBT) and gut-directed hypnotherapy.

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
