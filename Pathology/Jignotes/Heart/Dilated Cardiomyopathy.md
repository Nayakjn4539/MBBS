---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 425
---

# Dilated Cardiomyopathy

### Dilated (Congestive) Cardiomyopathy

Dilated cardiomyopathy (DCM) is the most common form of cardiomyopathy (accounting for about 90% of cases). It is a primary myocardial disease characterized by gradually progressive cardiac failure along with progressive dilation of all the four chambers of the heart. 

#### Etiopathogenesis (Causes)
While the exact etiology is often unknown (idiopathic), several hypotheses and associations have been identified:
*   **Genetic Factors**: Up to 50% of cases are causal to genetic mutations. 
    *   **Titin truncation mutations**: Represent up to 20% of cases of DCM.
    *   **Sarcomere proteins**: Inherited mutations in proteins such as cardiac troponin-T and I, $\beta$- and $\alpha$-[[myosin]], and $\alpha$-cardiac actin.
    *   **Dystrophin gene mutation**: An abnormality in this cytoskeletal protein gene on the X-chromosome is responsible for [[muscular dystrophy]] as well as dilated cardiomyopathy.
*   **Viral Myocarditis**: There is a possible association with prior viral myocarditis, especially by coxsackievirus B, due to the presence of viral nucleic acids in the myocardium.
*   **Toxic Exposures**: 
    *   **Alcohol**: Chronic alcoholism is a prominent cause, leading to alcoholic cardiomyopathy. This may be due to alcohol-induced [[Vitamin B1|thiamine deficiency]] resulting in beri-beri heart disease.
    *   **[[Cobalt]]**: Historically associated with the consumption of large quantities of cobalt-treated beer, causing direct toxic injury to the heart, termed beer drinkers' myocardiosis.
    *   **Chemotherapy Drugs**: Cardiotoxic agents like [[doxorubicin]], adriamycin, and other anthracyclines.
*   **Pregnancy**: Termed peripartum cardiomyopathy, it can develop in poorly nourished women within a month before or after delivery.
*   **Metabolic Diseases**: Conditions like haemochromatosis (iron overload) can manifest as dilated cardiomyopathy.

#### Pathophysiology
The fundamental defect in dilated cardiomyopathy is impaired **systolic (contractile) dysfunction**. The weakened heart muscle cannot pump blood efficiently, leading to progressive dilatation of the ventricles and atria to accommodate the increasing end-diastolic volumes, ultimately resulting in [[Heart failure|congestive heart failure]].

#### Morphologic Features

**Gross Appearance:**
*   The heart is enlarged, heavy (often over 500 gm), and flabby.
*   **Four-chamber dilatation** and hypertrophy are evident.
*   The ventricular wall thickness may be relatively thin, normal, or thickened, but the chamber lumens are massively dilated.
*   **Mural thrombi** are common (e.g., at the apex of the left ventricle) due to poor contractile function and stasis of blood.
*   The coronary arteries are usually patent and free of significant obstructive disease.

**Microscopic Appearance:**
The histologic changes are generally non-specific:
*   Variable degrees of **myocyte hypertrophy**.
*   Scattered areas of **interstitial fibrosis**.
*   In cases caused by titin-truncating mutations, enlarged, bizarre, hyperchromatic nuclei (likened to "**Ninja stars**") are frequently seen.

> [!warning] Diagram Alert
> Microscopic view of dilated cardiomyopathy showing myocyte hypertrophy, interstitial fibrosis (stained blue with Masson trichrome), and enlarged "Ninja star" nuclei

#### Clinical Features and Complications
*   **Presentation**: Occurs more often in adults and typically presents with symptoms of progressive cardiac failure (e.g., dyspnea, fatigue, edema).
*   **Complications**: 
    *   **Thromboembolism**: Due to the dislodgment of mural thrombi formed in the dilated chambers.
    *   **[[Common pre-operarive problems and management#Arrhythmias|Arrhythmias]]**: Disruption of the conduction system by interstitial fibrosis or myocardial stretch can lead to severe rhythm disturbances and [[sudden cardiac death]].
*   **Prognosis**: Historically, the disease has a poor prognosis, with an average survival from onset to death of less than 5 years without intervention. Advanced cases may require a cardiac transplantation.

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
