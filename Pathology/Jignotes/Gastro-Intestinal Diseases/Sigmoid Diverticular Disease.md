---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 613
---


# Sigmoid Diverticular Disease (Diverticulosis Coli)

## Definition and Pathology
Diverticulosis coli (commonly referred to as [[diverticular disease]]) is an anatomical abnormality characterized by the formation of diverticula. These lesions are outpouchings or herniations of the mucosa and submucosa of the colon through its muscular wall. 

> [!warning] Diagram Alert
> cross-section of the colon wall showing mucosal and submucosal herniation through the muscularis layer to form a diverticular sac

## Epidemiology and Demographics
The prevalence of the disease shows distinct age and geographic distributions:
*   **Age:** It is rare in individuals under 30 years of age, and its incidence increases progressively with advancing age.
*   **Geography:** Multiple diverticula of the colon are extremely common in Western societies. In contrast, the condition is seen much less frequently in tropical countries and in Japan.

## Etiology and Pathogenesis
*   **Dietary Factors:** The high prevalence of this condition in Western societies is believed to be primarily due to the ingestion of a *low-fibre diet*. 
*   **Mechanism:** The lack of dietary bulk leads to altered colonic motility and increased intraluminal pressure, which forces the inner layers (mucosa and submucosa) to protrude through focal weaknesses in the colonic muscle wall.

## Clinical Features
Patients with diverticulosis present with a varying spectrum of clinical manifestations:
1.  **Asymptomatic:** The vast majority of cases remain completely asymptomatic throughout life. The condition is frequently detected only as an incidental finding during an autopsy or routine bowel investigations.
2.  **Symptomatic:** A proportion of patients develop clinical symptoms, which typically include:
    *   Low [[Chronic abdominal pain|abdominal pain]]
    *   Abdominal distension
    *   [[Constipation]]
    *   Intermittent [[Upper GI bleeding|gastrointestinal bleeding]]

*Mnemonic for Symptomatic Diverticular Disease:*
**ABCD**
*   **A**bdominal pain (low)
*   **B**leeding (intermittent)
*   **C**onstipation
*   **D**istension

## Complications
While the presence of uninflamed diverticula is often benign, it can lead to severe secondary complications:
*   **Diverticulitis:** Inflammation or infection of the diverticular sacs.
*   **[[Cystic lesions of the Liver#Pyogenic Liver Abscess|Pyogenic liver abscess]]:** Severe diverticulitis can act as a source of gastrointestinal infection that spreads through the portal venous system. This vascular seeding results in portal pyaemia (septic emboli), ultimately leading to the formation of a pyogenic liver abscess.

## Summary Table: Key Features of Diverticular Disease

| Feature | Description |
| :--- | :--- |
| **Primary Lesion** | Herniation of mucosa and submucosa through the colonic muscle wall |
| **Major Risk Factor** | Low-fibre diet |
| **Most Common Demographics** | Elderly individuals; Western populations |
| **Clinical Presentation** | Mostly asymptomatic; can cause low abdominal pain, constipation, abdominal distension, and bleeding |
| **Major Complications** | Diverticulitis, portal pyaemia, pyogenic liver abscess |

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
