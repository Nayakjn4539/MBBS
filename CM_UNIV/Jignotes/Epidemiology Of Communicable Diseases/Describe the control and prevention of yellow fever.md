---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 165
---

# Describe the control and prevention of yellow fever

### **Epidemiology of Yellow Fever**

**Yellow Fever** is a zoonotic acute viral hemorrhagic disease characterized by severe hepatic and renal involvement. 

#### **1. Agent and Host Factors**
*   **Agent:** *Flavivirus fibricus*, a Group B Arbovirus belonging to the Togavirus (Flaviviridae) family. 
*   **Natural Host/Reservoir:** 
    *   *Jungle areas:* Monkeys and forest mosquitoes.
    *   *Urban areas:* Man (clinical and subclinical cases) and *Aedes aegypti* mosquitoes.
*   **Risk of Human-to-Human Transmission:** Direct person-to-person transmission does *not* occur. The virus strictly requires a mosquito vector to spread from an infected human to a susceptible human.

#### **2. Transmission Cycles**
> [!warning] Diagram Alert
> Flowchart of Yellow Fever Transmission Cycles highlighting the Jungle, Intermediate, and Urban cycles involving monkeys, mosquitoes, and humans

Transmission occurs via the bite of infected mosquitoes in three distinct cycles:

| **Cycle Type** | **Vector** | **Transmission Pattern** | **Epidemiological Feature** |
| :--- | :--- | :--- | :--- |
| **Jungle (Sylvatic)** | *Haemagogus* spp. (Americas), *Aedes africanus* (Africa) | Monkey $\rightarrow$ Mosquito $\rightarrow$ Monkey | Accidental transmission to humans entering forests (e.g., woodcutters, hunters). |
| **Intermediate** | Semi-domestic mosquitoes | Monkey $\rightarrow$ Mosquito $\rightarrow$ Human | Most common outbreak type in Africa; affects multiple separate villages simultaneously. |
| **Urban** | *Aedes aegypti* | Human $\rightarrow$ *Aedes aegypti* $\rightarrow$ Human | Causes large explosive epidemics in densely populated areas with non-immune populations. |

> *Note:* The extrinsic incubation period in mosquitoes is 8-12 days, after which the mosquito remains infective for life. Transovarial transmission in mosquitoes ensures virus survival during dry seasons.

#### **3. Incubation Period**
*   **3 to 6 days** (6 days is the universally recognized period under International Health Regulations).

#### **4. Clinical Picture**
The disease spectrum ranges from subclinical infections to malignant hemorrhagic fever.
*   **Mild form:** Transient fever, headache, nausea, and epistaxis lasting 2-3 days.
*   **Severe (Malignant) form:** Diphasic course. The second phase is characterized by jaundice, albuminuria/anuria, shock, agitation, stupor, and coma.
*   **Hemorrhagic manifestations:** Black vomit (hematemesis), melena, and epistaxis.
*   **Case Fatality Rate (CFR):** Exceedingly high, reaching up to **80%** in severe cases.

💡 **Mnemonic for Severe Yellow Fever:** **"YELLOW"**
*   **Y**ellow skin & sclera (Jaundice)
*   **E**pistaxis & Ecchymosis 
*   **L**iver and renal failure
*   **L**eukopenia 
*   **O**liguria / Anuria
*   **W**eird black vomit (Hematemesis)

#### **5. Diagnosis and Clinical Relevance**
*   **Laboratory:** Urine shows hematuria and albuminuria; blood shows marked leukopenia (most prominent by day 5). 
*   **Confirmation:** Virus isolation from blood (by inoculation into suckling mice or tissue culture) or serology (four-fold rising titre in paired sera).
*   **<u>CLINICAL RELEVANCE</u>:** **Liver biopsy is strictly contraindicated** in suspected Yellow Fever patients due to the massive risk of uncontrollable bleeding from hemorrhagic diathesis.

#### **6. Treatment**
*   **No specific antiviral treatment exists.** Management is purely supportive: fluid rehydration, fever control, and oxygen.
*   Associated secondary bacterial infections are managed with antibiotics.

---

### **Prevention and Control**

#### **1. Vaccination (17D Vaccine)**
Vaccination is the most effective control strategy, particularly since Jungle Yellow Fever cannot be vector-controlled easily. 

*   **Type:** Live attenuated, lyophilized (freeze-dried) vaccine.
*   **Strain:** 17D strain (cultured in chick embryos).
*   **Dose & Route:** 0.5 ml, Subcutaneous injection at the deltoid insertion.
*   **Storage & Reconstitution:** Store at -30°C to +5°C. Must be reconstituted with cold physiological saline and used within **half an hour**. 
*   **Immunity:** Develops 7 to 10 days post-vaccination and lasts for life.
*   **Contraindications:** 
    *   Children under 9 months (routine).
    *   Severe egg protein allergy.
    *   HIV/AIDS patients.
*   **<u>CLINICAL RELEVANCE</u>:** Yellow fever vaccine and Cholera vaccine interact negatively; a gap of at least **3 weeks** must be maintained between them. Furthermore, it is the *only* live vaccine that can be administered during pregnancy if the risk of exposure during an outbreak outweighs vaccine risks.

#### **2. Vector Control and Surveillance**
*   **Anti-Mosquito Measures:** Source reduction (eliminating breeding places of *Aedes aegypti* like broken bottles, coconut shells, tires), application of anti-larval and anti-adult insecticides. 
*   **Personal Protection:** Use of mosquito nets, insect repellents (DEET), window screens, and protective clothing.
*   **Surveillance Indices:** The **Aedes aegypti index** (Breteau index) must be strictly maintained at **< 1%** in towns and seaports to ensure freedom from the disease.

#### **3. International Health Regulations (IHR)**
*   **Vaccination Certificate:** For international travel, an International Certificate of Vaccination is required. As per the 2016 IHR amendment, validity begins 10 days after vaccination and extends for the **duration of the life** of the vaccinated person.
*   **Quarantine:** Unvaccinated travelers arriving from endemic zones must be quarantined in a mosquito-proof ward for **6 days** (the maximum incubation period).
*   **Port Regulations:** Aircraft and ships arriving from endemic areas undergo strict aerosol insecticide spraying. Airports must maintain a mosquito-free perimeter of at least **400 meters**.

#### **4. The EYE Strategy**
The *Elimination of Yellow Fever Epidemic (EYE)* Strategy, developed by WHO, UNICEF, and GAVI, operates on three core objectives to tackle urban outbreaks:
1.  Protect at-risk populations.
2.  Prevent international spread.
3.  Contain outbreaks rapidly through emergency vaccination campaigns.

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
