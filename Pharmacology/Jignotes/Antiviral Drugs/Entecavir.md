---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1103
---

# Entecavir

Entecavir is a potent nucleoside analogue (specifically a guanosine analogue) classified under [[nucleoside reverse transcriptase inhibitors]] (NRTIs). It is primarily used as a first-line antiviral agent for the treatment of chronic Hepatitis B virus ([[Hepatitis B|HBV]]) infection. 

#### Clinical Efficacy and Outcomes
Continuous treatment with Entecavir over 2 to 3 years yields significant clinical, biochemical, and virological improvements. A major long-term clinical benefit of Entecavir therapy is the reduction in the risk of developing [[hepatocellular carcinoma]] compared to untreated historical controls.

**Efficacy Profile based on HBeAg Status (After 2-3 Years of Therapy)**

| Clinical Marker | HBeAg-Positive Individuals | HBeAg-Negative Individuals |
| :--- | :--- | :--- |
| **Virological Suppression** | 61% | 90% - 91% |
| **[[Alanine transaminase\|Alanine aminotransferase]] (ALT) Normalization** | 68% - 81% | 78% - 88% |
| **HBeAg Loss** | 22% - 25% | Not Applicable |
| **[[Hepatitis B\|HBsAg]] Loss** | 4% - 5% | < 1% (at 1 year) |

#### Combination Therapy
While monotherapy is standard, [[Palonosetron#Combination Therapy|combination therapy]] may be indicated in specific clinical scenarios:
* **High Viral Load:** In individuals with HBV DNA levels of $10^8$ or greater, combining Entecavir with Tenofovir disoproxil fumarate (TDF) is superior to Entecavir alone.
* **Treatment Failure or Severe Disease:** Nucleoside/nucleotide combination therapy is also utilized for patients with decompensated cirrhosis or in individuals experiencing a virological breakthrough while on Entecavir or TDF monotherapy.

#### Pharmacokinetics and Special Populations
* **Pediatric Use:** An Entecavir oral solution is approved for children older than 2 years. Dosing is weight-based for children up to 30 kg.
* **Geriatric Use:** Elderly patients exhibit approximately 29% higher systemic exposure to Entecavir following a single 1-mg dose compared to young, HBV-seronegative volunteers. This increase is primarily attributed to age-related declines in [[Renal Function Tests|renal function]].
* **Pregnancy:** The safety profile of Entecavir during pregnancy remains unknown.

#### Adverse Effects and Clinical Warnings

> [!warning] Diagram Alert
> Flowchart demonstrating the timeline and monitoring protocol for a patient discontinuing Entecavir therapy to prevent severe acute exacerbation of Hepatitis B

* **Discontinuation Flares:** Severe acute exacerbations of HBV (hepatic flares) have been reported in patients who discontinue anti-HBV therapy. Hepatic function must be monitored closely with both clinical and laboratory follow-ups for at least several months after stopping Entecavir.
* **Severe Hepatic Complications:** In patients with decompensated cirrhosis, the use of Entecavir carries a risk of [[Metabolic Acidosis|lactic acidosis]] and severe hepatomegaly with steatosis.
* **Common Adverse Reactions:** The most frequently reported, albeit milder, side effects include:
  * Headache
  * Fatigue
  * Dizziness
  * Nausea
* **Renal Safety:** Unlike some other anti-HBV agents like Adefovir, nephrotoxicity is distinctly uncommon with Entecavir. 

**Mnemonic to remember major Entecavir adverse effects/warnings: "H-A-L-T"**
* **H**epatitis B exacerbation (if stopped abruptly)
* **A**cidosis (Lactic acidosis in cirrhosis)
* **L**iver enlargement (Hepatomegaly with steatosis)
* **T**iredness (Fatigue, along with headache and nausea)

#### Drug Resistance and Coinfection Challenges
* **[[HIV  AIDS|HIV]] Coinfection:** There is a substantial risk for the development of resistance to nucleoside reverse transcriptase inhibitors in patients with HBV/HIV coinfection, particularly if the HIV infection is not being simultaneously treated.
* **Cross-Resistance:** Patients harboring [[Lamivudine]]-resistant HBV strains typically do not respond to Entecavir (nor to [[Telbivudine]]). In such cases, alternative agents like [[Tenofovir]] must be considered.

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
