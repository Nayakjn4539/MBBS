---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 237
---

# Amebiasis

## Etiology
*   **Causative Organism:** Caused by the protozoan *[[Entamoeba histolytica]]*.
*   **Non-pathogenic Variants:** Other non-pathogenic species, such as *Entamoeba coli*, may also be present as commensals in the human gastrointestinal tract.

## Epidemiology
*   **Prevalence:** It is the third leading parasitic cause of death worldwide. It is more commonly seen in tropical regions and areas characterized by low socioeconomic status and poor sanitation.
*   **Transmission:** Occurs via the **feco-oral route**. Drinking contaminated water and eating improperly cooked meals are frequent sources of infection.
*   **Infectious Form:** The **amoebic cysts** are the infectious form, whereas trophozoites do not transmit the infection. 
*   **Characteristics of Cysts:** The cysts are nucleated and highly resistant to low temperatures, chlorination of water, gastric acidity, and digestive enzymes. In contrast, trophozoites easily succumb to environmental factors.

## Pathogenesis
*   **Ingestion and Excystation:** Upon ingestion, the resilient amoebic cysts pass through the stomach and excyst in the large intestines to produce motile trophozoites.
*   **Intestinal Invasion:** The trophozoites attach to the colonic mucosa, multiply, and cause tissue destruction via various cellular products.
*   **Ulcer Formation:** This mucosal destruction leads to the formation of characteristic **flask-shaped ulcers**. Notably, there is very little local inflammatory response. Organisms can spread laterally from these ulcerated areas causing further destruction.
*   **Extra-intestinal Spread:** Trophozoites can invade the blood vessels and reach the liver, producing similar necrotic lesions without a significant inflammatory reaction.

> [!warning] Diagram Alert
> Flowchart depicting the life cycle and pathogenesis of Entamoeba histolytica, from cyst ingestion to the formation of flask-shaped ulcers and extra-intestinal dissemination to the liver

## Clinical Features
The clinical spectrum varies from asymptomatic carriers to severe intestinal or extra-intestinal disease. Severe disease is more likely in young or malnourished children and patients on corticosteroid therapy.

### Symptomatic Intestinal Amoebiasis (Amoebic Dysentery)
*   **Presentation:** Can manifest anytime after infection; even asymptomatic carriers can develop invasive disease later.
*   **Symptoms:** Abdominal colic, loose stools with or without blood (dysentery), and tenesmus. Fever may occasionally be present.
*   **In Children:** Less common than bacillary dysentery in children. It should be suspected when a patient with dysentery does not respond to two drugs sensitive to *[[Shigella]]* in that area. Young children may present with acute colitis accompanied by severe dehydration and dyselectrolytaemia.
*   **Chronic Amoebiasis:** More frequently observed in adults.

### Systemic or Extra-intestinal Amoebiasis
*   **Hepatic Involvement:** Can manifest as a diffuse hepatitis-like picture with hepatomegaly.
*   **[[Amoebic Liver Abscess]]:** Seen in <1% of infected individuals. 
    *   **Features:** Usually single and located in the right lobe of the liver. Presents with high fever, abdominal pain, and tender hepatomegaly.
    *   **Associated Findings:** Reactionary changes in the adjacent right lung or pleura.
    *   **Complications:** Risk of rupture into the abdominal or thoracic cavity. 
    *   **Abscess Contents:** Characteristically described as thick, chocolate-brown fluid resembling **"anchovy sauce"**, containing lysed RBCs.
*   **CNS Involvement:** Rarely, it can cause [[Acute Bacterial Meningitis|meningoencephalitis]].

**Mnemonic for Clinical Features of Amoebic Liver Abscess:** **T-H-A-R**
*   **T**ender hepatomegaly
*   **H**igh fever
*   **A**nchovy sauce aspirate
*   **R**ight lobe (most common site)

## Diagnosis
*   **Stool Examination:** The primary diagnostic method. 
    *   A fresh stool sample (examined within 30 minutes of passage) may reveal **motile trophozoites with ingested RBCs**.
    *   Repeated stool examinations (at least 3) are recommended to increase the diagnostic yield.
*   **Serological Tests:** Helpful in diagnosis but can remain positive in asymptomatic carriers. **Indirect haemagglutination** is considered the most sensitive serological test.
*   **Imaging:** [[Ultrasonography]] of the abdomen is highly sensitive for detecting an amoebic liver abscess and evaluating its proximity to the diaphragm.
*   **Aspiration:** Needle aspiration of the liver abscess reveals the typical chocolate-brown "anchovy sauce" fluid, confirming the diagnosis.

## Management
The treatment strategy depends on whether the disease is restricted to the intestinal lumen or involves tissue invasion.

### Intestinal Disease (Luminal Agents)
Used to eradicate cysts in all infected individuals, including asymptomatic carriers, to prevent transmission and future invasive disease.
*   **[[Dilozanide furoate#Diloxanide Furoate|Diloxanide Furoate]]:** 20 mg/kg/day PO divided every 8 hours for 10 days. Side effects include nausea and flatulence.
*   **Other options:** Iodoquinol, [[Paromomycin]].

### Extraintestinal Disease or Invasive Colitis (Tissue Amoebicides)
*   **[[Metronidazole]]:** The drug of choice for invasive disease (amoebic dysentery and liver abscess).
    *   Dose: 20 mg/kg/day PO divided every 8 hours for 21 days OR 50 mg/kg/day PO divided every 8 hours for 7 days.
    *   Side effects: Diarrhea, leukopenia, metallic taste.
*   **[[Secnidazole]]:** 30 mg/kg PO single dose (for hepatic amebiasis, treated for 5 days). Side effects include nausea, gastritis, metallic taste, and rarely leukopenia and peripheral neuropathy.
*   **[[Dehydroemetine]]:** 1–3 mg/kg/day PO divided every 8 hours for 10–15 days or 1 mg/kg/day IM for 7–10 days. Used less frequently due to renal and cardiac toxicity (requires hospitalization).
*   **[[Chloroquine]]:** Concentrates in the liver, making it useful as an adjunct for amoebic liver abscess. Dose: 10 mg/kg/day PO divided every 8 hours for 14–21 days.

### Surgical Management
*   Surgical intervention or ultrasound-guided aspiration is recommended for an amoebic liver abscess if there is a poor response after one week of treatment with amoebicidal drugs, or if there is an imminent risk of rupture.

### General Approach to Dysentery
*   Amoebic dysentery is treated specifically only if first-line and second-line antibiotics for common bacterial causes like *Shigella* have failed, or if stool microscopy explicitly shows trophozoites of *Entamoeba histolytica*.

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
