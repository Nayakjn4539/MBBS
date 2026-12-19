---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 601
---

### **Yersinia and Gastrointestinal Disease**

**Overview of Gastrointestinal Yersiniosis**
While _Yersinia pestis_ is famously known for causing plague, its genetic relatives `Yersinia enterocolitica and `Yersinia pseudotuberculosis primarily target the gastrointestinal tract. These organisms are Gram-negative, facultative intracellular bacilli that cause an acute diarrheal illness, which can sometimes present with localized abdominal complications.

**Transmission and Sources**

- **Fecal-oral route:** The primary mode of transmission.
- **Dietary exposure:** Most commonly acquired through the ingestion of contaminated food (especially raw or undercooked pork) or unpasteurized milk.
- **Zoonotic transmission:** Direct contact with `infected pets or farm animals is a well-documented source of infection.
- _Environmental resilience:_ _Yersinia_ species can multiply at refrigeration temperatures (4°C), increasing the risk of transmission via improperly stored food products.

**Pathogenesis and Molecular Mechanisms**
_Yersinia_ species possess highly sophisticated virulence factors that subvert host immune defenses:

- **Invasion:** Following ingestion, the bacteria preferentially invade `M cells overlying the `Peyer patches within the `terminal ileum.
- **Type III Secretion System:** A hollow, syringe-like structure projects from the bacterial surface to bind host cells. This system is encoded by a plasmid-borne complex of genes known as the `Yop virulon.
- **Yersinia Outer Proteins (Yops):** The secretion system injects bacterial proteins directly into the host cell cytoplasm:
  - _YopE, YopH, and YopT:_ Actively block phagocytosis by inactivating host molecules that regulate actin polymerization.
  - _YopJ:_ Inhibits signaling pathways activated by lipopolysaccharides (LPS), effectively blocking the production of pro-inflammatory cytokines and blunting the host's immune response.
- **Iron Affinity:** The bacteria utilize iron as a vital growth factor. In patients with iron overload syndromes (e.g., hemochromatosis), `Yersinia virulence is drastically amplified, leading to severe systemic dissemination.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Yersinia enterocolitica, tracing from oral ingestion to the invasion of M cells in the terminal ileum, replication within Peyer patches, injection of Yops via Type III secretion system, and subsequent spread to mesenteric lymph nodes

**Morphologic Features and Sites of Involvement**

- **Primary Sites:** The infection has a strong tropism for the `terminal ileum`, appendix, and right colon.
- **Gross Pathology:** The bowel wall exhibits marked thickening and mucosal ulceration (ileitis). The draining regional lymph nodes become significantly enlarged, edematous, and inflamed (`mesenteric lymphadenitis).
- **Microscopic Pathology:** Neutrophilic infiltrates accumulate heavily in the affected mucosa and lymph nodes. _Y. pseudotuberculosis_ (and occasionally _Y. enterocolitica_) characteristically forms distinct microabscesses bordered by epithelioid cells, creating recognizable granulomas.

**Clinical Features**

- **Enterocolitis:** The most common presentation, characterized by fever, abdominal pain, and diarrhea (which may become bloody).
- **Pseudoappendicitis:** A classic clinical hallmark, predominantly seen in older children and young adults. The severe right lower quadrant pain secondary to `terminal ileitis and `mesenteric lymphadenitis`closely mimics acute`appendicitis, often leading to unnecessary surgical exploration.
- **Post-infectious Complications:**
  - [[Reactive arthritis]]: Often develops weeks after the gastrointestinal symptoms resolve, particularly in patients who carry the HLA-B27 antigen.
  - [[Erythema nodosum]]: Tender, erythematous subcutaneous nodules typically presenting on the anterior shins.

**Laboratory Diagnosis**

| Diagnostic Modality | Findings and Clinical Utility                                                                                                                                                                                                                                                  |
| :------------------ | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Stool Culture**   | The definitive diagnostic tool. Finding a stool culture positive for _Yersinia_ is considered a laboratory critical value. Cold enrichment techniques (incubating the sample at 4°C) can be utilized to improve the yield of the organism over competing normal gut flora. |
| **Blood Culture**   | Reserved for cases with suspected bacteremia, particularly in immunocompromised patients or those with iron overload.                                                                                                                                                          |
| **Serology**        | Agglutination titers can be useful retrospectively, especially when investigating post-infectious sequelae like `reactive arthritis` after the bacteria have already been cleared from the stool.                                                                              |
| **Histopathology**  | Biopsies from the terminal ileum or excised lymph nodes reveal characteristic microabscesses, granulomas, and neutrophilic inflammation.                                                                                                                                       |

**Mnemonic for Yersinia Enterocolitica**
Remember **P-I-G-S** to recall the high-yield associations:

- **P** = **P**seudoappendicitis (mimics appendicitis) & **P**ork (common transmission source)
- **I** = **I**leitis & **I**ron overload (highly enhances virulence)
- **G** = **G**I symptoms (bloody diarrhea) & **G**rows in cold temperatures
- **S** = **S**tool culture (critical diagnosis) & **S**ecretion system (Type III injecting Yops)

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
