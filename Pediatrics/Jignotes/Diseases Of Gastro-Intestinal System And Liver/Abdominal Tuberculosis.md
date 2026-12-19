---
status: pending
tags: []
subject: Pediatrics
topic: Diseases Of Gastro-Intestinal System And Liver
up: 277
---

# Abdominal Tuberculosis

**Etiopathogenesis and Routes of Spread**
Abdominal tuberculosis is an extrapulmonary manifestation of infection by [[Mycobacterium tuberculosis]]. The infection typically reaches the gastrointestinal tract and abdominal cavity through the following routes:
*   **Hematogenous spread:** Dissemination from a primary focus, usually located in the lungs.
*   **Local extension:** Direct spread from infected abdominal lymph nodes or adjacent intestinal structures.
*   **Ingestion:** Swallowing of infected sputum containing tubercle bacilli, which is especially common in patients with active pulmonary tuberculosis.

> [!warning] Diagram Alert
> Flowchart depicting the routes of spread and pathogenesis of abdominal tuberculosis

**Major Clinical Presentations**
The disease primarily manifests in two major forms within the abdomen:

**1. Tuberculous Peritonitis**
*   This presentation is relatively uncommon in pediatric patients.
*   It arises primarily from hematogenous dissemination or contiguous spread from infected mesenteric lymph nodes.
*   *Key Features:* Low-grade fever, [[Chronic abdominal pain|abdominal pain]], progressive weight loss, and the development of [[ascites]].

**2. Tuberculous Enteritis**
*   The most frequently involved anatomical sites are the small intestine and the appendix.
*   The infection is characterized by the formation of tuberculous ulcers in the intestinal mucosa, which can eventually heal with fibrosis, leading to the development of intestinal strictures.
*   *Key Features:* Low-grade fever, weight loss, altered bowel habits (chronic diarrhea or [[constipation]]), and features of sub-acute intestinal obstruction secondary to stricture formation. 

**Clinical Features**
The clinical profile of abdominal tuberculosis can be insidious and variable:
*   **Constitutional Symptoms:** Low-grade fever, anorexia, and significant weight loss or failure to thrive.
*   **Gastrointestinal Symptoms:**
    *   Abdominal pain.
    *   Changes in bowel habits, commonly presenting as chronic diarrhea, or constipation.
    *   Progressive abdominal distension secondary to ascites.
    *   Signs of [[Intestinal Obstruction in neonate|intestinal obstruction]] (cramping pain, vomiting, distension).

*Mnemonic for Abdominal TB symptoms: **A B C D E F***
*   **A**scites / **A**bdominal pain
*   **B**owel obstruction (sub-acute)
*   **C**onstipation
*   **D**iarrhea (chronic)
*   **E**nteritis
*   **F**ever (low-grade) / **F**altering growth (weight loss)

**Diagnostic Investigations**
Establishing the diagnosis requires a combination of clinical suspicion, imaging, and tissue analysis, as bacteriological confirmation is often challenging:
*   **[[Tuberculosis\|Mantoux test]] (Tuberculin Skin Test):** Usually positive, indicating prior exposure or active infection.
*   **Radiology ([[Ultrasonography]] and [[Computed Tomographyscan|CT scan]]):** These are the primary radiological modalities for evaluating the abdomen. They typically reveal enlarged, often caseating abdominal lymph nodes and may demonstrate ascites or bowel wall thickening.
*   **GI Endoscopy and Biopsy:** Endoscopy is a very important diagnostic tool for evaluating tuberculous enteritis. Taking a biopsy allows for histopathological confirmation of the disease (e.g., identifying caseating granulomas).
*   **AFB isolation:** Directly isolating Acid-Fast Bacilli from abdominal sites (like ascitic fluid) is notoriously difficult and usually "not seen" on routine smears.

**Differential Diagnosis**
Given its vague and overlapping symptoms, abdominal tuberculosis must be differentiated from other chronic gastrointestinal disorders:
*   [[Crohn's disease]] (inflammatory bowel disease).
*   [[Celiac disease]].
*   [[Acute appendicitis]] (can be simulated by acute presentations of ileocecal TB).
*   Other causes of chronic diarrhea and malabsorption.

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
