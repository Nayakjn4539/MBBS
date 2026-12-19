---
status: pending
tags: []
subject: Obstetrics
topic: Hemorrhage In Early Pregnancy
up: 106
---
# Septic Abortion

### Definition
Septic abortion is defined as any abortion (spontaneous or induced) complicated by intrauterine infection and pelvic sepsis. 
Clinically, an abortion is diagnosed as septic when the following criteria are fulfilled:
1. **Pyrexia:** Temperature of $\ge 100.4^\circ\text{F}$ ($38^\circ\text{C}$) persisting for 24 hours or more.
2. **Purulent Discharge:** Foul-smelling, offensive, or purulent vaginal discharge.
3. **Pelvic Infection Signs:** Lower abdominal pain, localized or generalized tenderness, and guarding.
### Epidemiology and Predisposing Factors
* **Incidence:** Accounts for approximately 10\% of all abortions requiring hospital admission. 
* **Underlying Pregnancy Loss:** Most commonly supervenes on an **incomplete abortion**, where retained, necrotic products of conception (POC) serve as a culture medium.
* **Primary Etiology:** 
  * **Unsafe / Illegally Induced Abortions:** Accounts for the vast majority of severe cases due to unsterile instruments, unauthorized and unskilled personnel, chemical abortifacients, incomplete mechanical evacuation, and inadvertent genital or visceral trauma.
  * **Spontaneous Miscarriages:** Can occur secondarily to ascending vaginal flora.
---
### Microbiology
The infection is typically **polymicrobial** and predominantly endogenous, originating from the normal cervicovaginal flora. Exogenous inoculation occurs during instrumentation in unsafe terminations.

| Pathogen Category                 | Specific Microorganisms                                                                                                                               | Clinical Significance                                                                            |
| :-------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------- |
| **Anaerobes**                     | *Bacteroides fragilis*, *Peptostreptococcus*, *[[Clostridium Perfringens]]* (*welchii*), *Clostridium sordellii*, *Fusobacterium*, *Tetanus bacillus* | Severe myonecrosis, gas gangrene, pelvic abscess, and rapid vascular collapse                    |
| **Aerobic Gram-Negative Bacilli** | *Escherichia coli* (most common aerobe), *Klebsiella pneumoniae*, *Pseudomonas aeruginosa*, *Proteus mirabilis*                                       | Production of lipopolysaccharide (LPS) endotoxin; trigger for endotoxic shock and DIC            |
| **Aerobic Gram-Positive Cocci**   | *Group A $\beta$-hemolytic Streptococcus* (*S. pyogenes*), *Staphylococcus aureus* (including MRSA), *Group B Streptococcus*                          | Toxic shock syndrome (TSST-1/exotoxins), extensive uterine tissue gangrene, and rapid bacteremia |

> **High-Yield Mnemonic for Mixed Sepsis:** **"B-C-E-S-T"**
> * **B** – *Bacteroides fragilis*
> * **C** – *Clostridium perfringens / sordellii*
> * **E** – *Escherichia coli*
> * **S** – *Streptococcus* (Group A / B / Peptostreptococci)
> * **T** – *Tetanus bacillus* / *Staphylococcus*

---
### Pathology and Spread of Infection
Infection spreads via direct mucosal continuity, lymphatics, venous channels, or traumatic structural perforation:
1. **Endomyometritis (80\%):** Infection remains localized to the retained conception tissues and superficial decidua, flanked by a protective leukocyte boundary.
2. **Parametritis and Salpingo-Oophoritis (15\%):** Microorganisms breach the uterine wall into the broad ligament cellular tissue (pelvic cellulitis) or traverse the fallopian tubes to involve ovaries and pelvic peritoneum, frequently forming a tubo-ovarian or pelvic abscess in the Pouch of Douglas (POD).
3. **Generalized Peritonitis and Endotoxemia (5\%):** Microabscess rupture, tubal spillage, or instrumental uterine/intestinal perforation leads to peritonitis, septicemia, bacteremic/endotoxic shock, and multiorgan failure.
---
### Clinical Staging / Grading
The clinical course is classified into three prognostic grades:

| Clinical Grade | Anatomical Extent | Common Clinical Scenario | Key Clinical Features |
| :--- | :--- | :--- | :--- |
| **Grade I** | Localized strictly to the uterus | Spontaneous incomplete abortion | Low-grade fever, uterine tenderness, purulent lochia, open internal os |
| **Grade II** | Spreads beyond uterus to adnexa, parametrium, or pelvic peritoneum | Incomplete or mechanically instrumented abortion | Spiking fever with rigors, marked adnexal tenderness, parametrial induration, fluctuant POD mass |
| **Grade III** | Generalized peritonitis, septic shock, jaundice, or acute renal failure | Unsafe, illegal, or criminal induced abortion | Dynamic ileus, board-like abdomen, cyanosis, hypotension, oliguria, jaundice, coagulopathy |

---
### Clinical Manifestations

>[!Warning] Diagram alert: 
>Flowchart showing clinical features and diagnostic evaluation of septic abortion from grade I to grade III
```mermaid
graph TD
    A["Suspected Septic Abortion<br>(History of Induced/Spontaneous Abortion with Fever, Pain, or Purulent Discharge)"] --> B["Primary Clinical Assessment & Baseline Triage"]

    B --> C["Core Clinical Hallmarks<br>• Pyrexia (≥ 100.4°F / 38°C) with Chills/Rigors<br>• Persistent Lower Abdominal/Suprapubic Pain<br>• Foul-smelling / Purulent Vaginal Discharge<br>• Variable Vaginal Bleeding"]

    C --> D["Initial Baseline Diagnostic Workup"]
    D --> D1["Microbiological Workup:<br>• High vaginal / endocervical swab Gram stain & aerobic/anaerobic culture<br>• Blood cultures (prior to antibiotics)"]
    D1 --> D2["Hematologic & Coagulation Profile:<br>• Complete Blood Count (marked polymorphonuclear leukocytosis, toxic granules, Hb%)<br>• Coagulation screening (PT, INR, aPTT, Platelet count, FDP/D-dimer)"]
    D2 --> D3["Biochemical & Metabolic Profile:<br>• Renal Function Tests (Blood urea, Serum creatinine, Serum electrolytes)<br>• Liver Function Tests (Total & conjugated bilirubin, transaminases)"]
    D3 --> D4["Essential Imaging Modalities:<br>• Pelvic/Transvaginal Ultrasonography (retained products, endometrial echo-complex, foreign body, uterine perforation, free fluid in pouch of Douglas)<br>• Plain Abdominal X-ray erect view (pneumoperitoneum indicating uterine perforation)"]

    D4 --> E{"Clinical Grading & Diagnostic Differentiation"}

    %% GRADE I BRANCH
    E -->|"Grade I"| G1["Grade I: Localized Intrauterine Infection"]
    G1 --> G1_Clin["Clinical Features:<br>• Infection strictly confined to the uterine cavity<br>• Mild-to-moderate pyrexia (usually < 101°F)<br>• Tachycardia proportional to temperature rise<br>• Mild lower abdominal tenderness localized to hypogastrium<br>• Speculum/PV: Patulous or open internal os with offensive purulent discharge<br>• Bimanual exam: Uterus slightly enlarged, soft, and tender; fornices free and nontender"]
    G1_Clin --> G1_Diag["Diagnostic Evaluation Findings:<br>• Moderate leukocytosis (WBC 12,000–16,000/mm³)<br>• Pelvic USG: Echogenic retained products of conception (RPOC) strictly within endometrial cavity; myometrium intact; no free pelvic fluid<br>• Normal renal and liver function test parameters"]

    %% GRADE II BRANCH
    E -->|"Grade II"| G2["Grade II: Pelvic Extension"]
    G2 --> G2_Clin["Clinical Features:<br>• Spread beyond uterus to parametrium, fallopian tubes, ovaries, and pelvic peritoneum<br>• High-grade continuous/remittent fever (> 101°F) with prominent chills and rigors<br>• Severe lower abdominal pain with localized hypogastric guarding and rebound tenderness<br>• Speculum/PV: Marked purulent discharge, cervical motion tenderness (positive 'chandelier sign')<br>• Bimanual exam: Restricted uterine mobility, bilateral boggy and tender fornices (parametritis/salpingo-oophoritis), or exquisitely tender fullness in the Pouch of Douglas (pelvic abscess)"]
    G2_Clin --> G2_Diag["Diagnostic Evaluation Findings:<br>• Marked leukocytosis (WBC > 16,000–25,000/mm³)<br>• Pelvic USG: Retained products along with thickened/edematous parametrium, complex tubo-ovarian masses, or fluctuant fluid collections in Pouch of Douglas<br>• Diagnostic posterior colpotomy or USG-guided aspiration: Gross purulent fluid confirms pelvic abscess"]

    %% GRADE III BRANCH
    E -->|"Grade III"| G3["Grade III: Generalized Peritonitis, Septic Shock, and Distant Organ Dysfunction"]
    G3 --> G3_Clin["Clinical Features:<br>• Generalized peritonitis: Generalized abdominal tenderness, board-like abdominal rigidity, absent bowel sounds (paralytic ileus)<br>• Septic shock / Endotoxic shock: Severe persistent hypotension (MAP < 65 mmHg), thready pulse, cold/clammy extremities (cold shock) or flushed warm skin (warm shock)<br>• Jaundice / Hemoglobinuria: Intravascular hemolysis typical of Clostridium perfringens sepsis<br>• Multi-Organ Dysfunction: Oliguria/anuria (acute renal failure), respiratory distress/tachypnea (ARDS), hemorrhagic diathesis/petechiae (DIC)"]
    G3_Clin --> G3_Diag["Diagnostic Evaluation Findings:<br>• Hematology: Extreme leukocytosis (> 25,000/mm³) or profound leukopenia (< 4,000/mm³), severe thrombocytopenia, fragmented RBCs (schistocytes)<br>• Coagulation panel: Markedly prolonged PT/aPTT, elevated D-dimer, hypofibrinogenemia (overt DIC)<br>• Biochemistry & ABG: Elevated serum creatinine and urea, metabolic acidosis with hyperlactatemia (> 2 mmol/L), hyperbilirubinemia, elevated transaminases<br>• Imaging:<br>  - Pelvic USG: Free fluid in peritoneal cavity, intra-myometrial gas shadows (gas gangrene)<br>  - Plain X-ray abdomen erect / Chest X-ray: Free crescentic air under diaphragm (pneumoperitoneum from perforation)"]
```
#### 1. History
* Concealed history of mechanical or medical interference (frequently withheld by patients due to medico-legal concerns).
* History of amenorrhea, abdominal pain/cramps, and vaginal bleeding followed by malodorous vaginal discharge.
#### 2. General Physical Examination
* **Fever:** High-grade pyrexia with chills and rigors indicates bloodstream invasion (bacteremia). 
  * *Critical Sign:* **Hypothermia** ($< 97^\circ\text{F}$ or $< 36^\circ\text{C}$) is an ominous sign indicating severe endotoxic collapse.
* **Pulse Rate:** Persistent, progressive tachycardia ($100\text{-}120\text{ beats/min}$ or out of proportion to temperature) is more significant than fever and flags extrauterine spread or systemic shock.
* **Blood Pressure:** Hypotension ($< 90\text{ mmHg}$ systolic) signifies septic shock.
* **Systemic Features:** Jaundice indicates *Clostridium perfringens* intravascular hemolysis or hepatic necrosis; tachypnea ($> 20\text{ breaths/min}$) indicates metabolic acidosis or acute lung injury.
#### 3. Abdominal Examination
* Lower abdominal tenderness, guarding, and rigidity.
* Distension with absent bowel sounds indicates secondary paralytic ileus or generalized peritonitis.
#### 4. Pelvic (Per Speculum and Bimanual) Examination
* Copious, purulent, offensive vaginal discharge.
* Soft, enlarged, subinvoluted, exquisitely tender uterus with a patulous or open internal os.
* Fornices are tender; unilateral or bilateral indurated fullness indicates parametritis.
* Soft, boggy, fluctuant, tender mass bulging into the posterior fornix indicates a pelvic abscess in the pouch of Douglas.
---
### Diagnostic Investigations
#### 1. Hematological & Serological Workup
* **Complete Blood Count:** Leukocytosis ($15,000\text{-}30,000/\mu\text{L}$) with a left shift; severe leukopenia ($< 4,000/\mu\text{L}$) marks severe sepsis.
* **Hemoglobin & Hematocrit:** Assesses ongoing hemorrhage and hemoconcentration caused by capillary extravasation.
* **Blood Grouping and Cross-Matching:** Essential for blood component transfusion.
#### 2. Microbiological Studies
* **Cervical & High Vaginal Swab:** Gram stain (evaluates for large Gram-positive clostridial bacilli or streptococcal chains) followed by aerobic and anaerobic culture with antimicrobial sensitivity.
* **Blood Cultures:** Drawn before initiating antibiotics during temperature spikes and rigors.
* **Urine Culture & Sensitivity:** Excludes concurrent urinary tract sepsis.
#### 3. Metabolic & Organ Function Profile
* **Renal Function Tests:** Blood urea nitrogen (BUN) and serum creatinine (monitors for Acute Tubular Necrosis).
* **Serum Electrolytes:** Evaluates $\text{Na}^+$, $\text{K}^+$, and $\text{HCO}_3^-$ (assesses metabolic acidosis and hyperkalemia).
* **[[Liver Function Tests]]:** Serum bilirubin and transaminases (evaluates hemolysis and hepatocellular injury).
* **Coagulation Profile (DIC Screen):** Platelet count, Prothrombin Time (PT), Activated Partial Thromboplastin Time (aPTT), Plasma Fibrinogen, and D-dimer / Fibrin Degradation Products (FDP).
#### 4. Imaging Modalities
* **Pelvic & Abdominal Ultrasonography (TVS/TAS):**
  * Identifies retained products of conception (thickened echogenic intracavitary echoes).
  * Detects pelvic hematoma, tubo-ovarian mass, or abscess in the pouch of Douglas.
  * Shows **physometra** (gas echoes inside the uterine cavity, highly suggestive of *Clostridium* infection).
  * Visualizes free fluid in the peritoneal cavity.
* **Plain X-Ray Abdomen (Erect Posture):** Free air under the diaphragm indicates instrumental uterine perforation with secondary hollow viscus (bowel) laceration.
* **Chest X-Ray:** Rules out atelectasis, septic emboli, pulmonary edema, or diffuse infiltrates indicating Acute Respiratory Distress Syndrome (ARDS).
---
### Complications
#### Immediate Life-Threatening Complications
1. **Severe Hemorrhage:** Due to incomplete placental detachment, uterine atony, or instrumental trauma to uterine vessels.
2. **Genital and Visceral Perforation:** Traumatic lacerations of the cervix, lower segment, uterine fundus, small bowel loops, or bladder.
3. **Generalized Peritonitis & Pelvic Abscess:** Ascending spread through tubal lumens or transmural microabscess rupture.
4. **Septic (Endotoxic) Shock:** Circulatory failure triggered by Gram-negative lipopolysaccharide or Gram-positive exotoxins, evolving through two distinct phases:
   * *Warm Phase (Hyperdynamic):* Peripheral vasodilatation, bounding pulse, tachycardia, warm flushed extremities, decreased systemic vascular resistance, and high cardiac output.
   * *Cold Phase (Hypodynamic):* Intense peripheral vasoconstriction, cold clammy extremities, ashen-gray cyanosis, hypotension, worsening oliguria, and profound lactic acidosis.
5. **Acute Kidney Injury (AKI):** Arises from hypovolemic hypoperfusion, sepsis-induced endotoxemia, or *Clostridium* exotoxins:
   * *Acute Tubular Necrosis (ATN):* Reversible patchy tubular injury; most common renal pathology.
   * *Bilateral Renal Cortical Necrosis (BRCN):* Extensive, irreversible ischemic cortical necrosis leading to persistent anuria.
6. **Disseminated Intravascular Coagulation (DIC):** Uncontrolled consumption of clotting factors and platelets triggered by endothelial damage and tissue factor release.
7. **Acute Respiratory Distress Syndrome (ARDS):** Alveolar capillary membrane damage with protein-rich fluid exudation and non-cardiogenic pulmonary edema.
#### Remote Sequelae
* **Chronic Pelvic Inflammatory Disease & Pelvic Pain:** Arising from organization of recurrent exudates and adhesions.
* **Mechanical Infertility:** Secondary to bilateral tubal occlusion, cornual block, or severe pelvic adhesions.
* **[[Ectopic Pregnancy]]:** Deranged tubal ciliary motility and architecture predispose to extrauterine nidation.
* **Asherman Syndrome:** Intrauterine synechiae and functional basalis layer destruction resulting from overzealous curettage on an infected, friable endometrium, causing hypomenorrhea, secondary amenorrhea, and recurrent pregnancy loss.
* [[Dyspareunia]]
* [[Obstetrics/Jignotes/Hemorrhage In Early Pregnancy/Ectopic Pregnancy|Ectopic Pregnancy]] in subsequent Gestations 
### Management Protocol

>[!Warning] Diagram alert: 
>Flowchart showing step by step management protocol for grade I grade II and grade III septic abortion
```mermaid
graph TD
    A["Suspected Septic Abortion<br>(Fever ≥ 100.4°F, Offensive Vaginal Discharge, Pelvic Pain)"] --> B["Immediate Hospitalization in Isolation & Emergency Workup"]

    B --> C["Initial Resuscitation & Diagnostic Investigations<br>(Airway, Breathing, Circulation & IV Crystalloids;<br>Cervical & Blood Cultures, CBC, Coagulation Profile, RFT, Pelvic USG;<br>Tetanus Toxoid & AGS/ATS Prophylaxis if Interference)"]

    C --> D["Empirical IV Broad-Spectrum Triple Antibiotic Regimen<br>(Ampicillin 1 g IV 6-hourly + Gentamicin 1.5 mg/kg IV 8-hourly + Metronidazole 500 mg IV 8-hourly)"]

    D --> E{"Clinical Grading of Septic Abortion"}

    %% GRADE I BRANCH
    E -->|"Grade I"| G1["Grade I: Infection Localized to the Uterus"]
    G1 --> G1_Check{"Is there excessive or brisk vaginal bleeding?"}
    G1_Check -->|"Yes"| G1_Yes["Excessive bleeding present"]
    G1_Check -->|"No"| G1_No["Excessive bleeding absent"]
    G1_Yes --> G1_Tx_Yes["Immediate gentle suction evacuation under antibiotic cover & oxytocics with blood transfusion as needed"]
    G1_No --> G1_Tx_No["Gentle suction evacuation of retained products scheduled within 24 hours of initiating IV antibiotics"]

    %% GRADE II BRANCH
    E -->|"Grade II"| G2["Grade II: Infection Spread to Parametrium, Adnexa, or Pelvic Peritoneum"]
    G2 --> G2_Support["Intensive Medical Management & Clinical Monitoring<br>(Maintain IV triple antibiotics, IV fluid resuscitation, blood transfusion, strict hourly urine output monitoring)"]
    G2_Support --> G2_BleedCheck{"Is there excessive or brisk vaginal bleeding?"}
    G2_BleedCheck -->|"Yes"| G2_B_Yes["Excessive bleeding present"]
    G2_BleedCheck -->|"No"| G2_B_No["Excessive bleeding absent"]
    G2_B_Yes --> G2_Tx_BYes["Urgent gentle uterine evacuation under IV antibiotic coverage"]
    G2_B_No --> G2_Tx_BNo["Withhold uterine evacuation for at least 48 hours until infection is controlled & localized, then perform gentle evacuation"]
    G2_Tx_BNo --> G2_AbscessCheck{"Is there a fluctuant pelvic abscess in the Pouch of Douglas on USG or rectal tenesmus?"}
    G2_AbscessCheck -->|"Yes"| G2_A_Yes["Pelvic abscess present"]
    G2_AbscessCheck -->|"No"| G2_A_No["Pelvic abscess absent"]
    G2_A_Yes --> G2_Tx_AYes["Perform posterior colpotomy with pus drainage (or USG-guided aspiration) & continue IV antibiotics"]
    G2_A_No --> G2_Tx_ANo["Continue IV antibiotic therapy until afebrile for 48–72 hours, then switch to complete oral antimicrobial course"]

    %% GRADE III BRANCH
    E -->|"Grade III"| G3["Grade III: Generalized Peritonitis, Septic Shock, Jaundice, or Acute Renal Failure"]
    G3 --> G3_ICU["Immediate ICU Transfer & Goal-Directed Resuscitation<br>(Central venous catheter, rapid IV crystalloids, vasopressor support, NG decompression for ileus, correction of DIC & ARF)"]
    G3_ICU --> G3_SurgCheck{"Are active indications for emergency laparotomy present?<br>(Uterine perforation/bowel injury, foreign body, gas gangrene, refractory septic shock, or unresponsive peritonitis)"}
    G3_SurgCheck -->|"Yes"| G3_S_Yes["Active surgical indications present"]
    G3_SurgCheck -->|"No"| G3_S_No["Active surgical indications absent"]
    G3_S_Yes --> G3_Tx_SYes["Emergency Exploratory Laparotomy:<br>• Thorough peritoneal toilet & drainage<br>• Surgical repair of uterine or intestinal laceration<br>• Total or subtotal hysterectomy for uterine gangrene, clostridial sepsis, multiple abscesses, or refractory shock"]
    G3_S_No --> G3_Tx_SNo["Continue aggressive ICU organ support & targeted broad-spectrum IV antimicrobials; proceed with gentle uterine evacuation once hemodynamically stabilized"]
```
#### General Resuscitative Principles
* **Immediate Hospitalization & Isolation:** Compulsory inpatient management under strict observation.
* **Resuscitation Priorities (ABC):**
  * Secure high-flow oxygen via venturi mask; prepare for endotracheal intubation if $\text{PaO}_2 < 65\text{ mmHg}$ or respiratory rate $> 40/\text{min}$.
  * Insert two large-bore ($16\text{-}18\text{ G}$) intravenous cannulae.
  * Rapid crystalloid volume expansion: Infuse $2\text{-}4\text{ L}$ of Normal Saline or Ringer's Lactate to maintain Central Venous Pressure (CVP) at $8\text{-}12\text{ cm H}_2\text{O}$ and hourly urinary output at $30\text{-}50\text{ mL/hr}$.
  * Place an indwelling Foley catheter to monitor precise hourly diuresis.
* **Tetanus and Gas Gangrene Prophylaxis:**
  * For history of illicit instrumentation or unknown immunization status: Administer Tetanus Toxoid along with Anti-Tetanus Serum (ATS) $3000\text{ units}$ intramuscularly.
  * Prophylactic Anti-Gas-Gangrene Serum (AGS) $8000\text{ units}$ intramuscularly.
* **Anti-D Immunoglobulin:** Administer $50\ \mu\text{g}$ (if gestational age $\le 12\text{ weeks}$) or $300\ \mu\text{g}$ (if $> 12\text{ weeks}$) intramuscularly to all non-sensitized Rh-negative women.
#### Antimicrobial Regimen
Empirical parenteral broad-spectrum antibiotic therapy covering Gram-positive aerobes, Gram-negative Enterobacteriaceae, and anaerobes must be instituted immediately after collecting blood, urine, and cervical swabs.

```mermaid
flowchart TD
    %% Triple Parenteral Antibiotic Regimen

    Root["TRIPLE PARENTERAL ANTIBIOTIC REGIMEN"]

    Root --> GP["Gram-Positive Aerobes"]
    Root --> GN["Gram-Negative Aerobes"]
    Root --> AN["Anaerobes"]

    GP --> Amp["Ampicillin 1 g IV every 6 hours"]
    GP --> PenG["Aqueous Penicillin G 5 MU IV every 6 hours"]
    Amp -.- OR1(["OR"]) -.- PenG

    GN --> Gent["Gentamicin 1.5 mg/kg IV every 8 hours"]
    GN --> Ceft["Ceftriaxone 1 g IV every 12 hours"]
    Gent -.- OR2(["OR"]) -.- Ceft

    AN --> Metro["Metronidazole 500 mg IV every 8 hours"]
    AN --> Clinda["Clindamycin 600–900 mg IV every 8 hours"]
    Metro -.- OR3(["OR"]) -.- Clinda

    %% Styling
    style Root fill:#1e3a8a,color:#fff,stroke:#3b82f6,stroke-width:2px
    style GP fill:#0f766e,color:#fff,stroke:#14b8a6
    style GN fill:#0f766e,color:#fff,stroke:#14b8a6
    style AN fill:#0f766e,color:#fff,stroke:#14b8a6
    style OR1 fill:#334155,color:#cbd5e1,stroke:#64748b
    style OR2 fill:#334155,color:#cbd5e1,stroke:#64748b
    style OR3 fill:#334155,color:#cbd5e1,stroke:#64748b
```

* **Alternative Broad-Spectrum Single/Double Regimens:** 
  * Piperacillin-Tazobactam ($4.5\text{ g IV } 8\text{-hourly}$) $\pm$ Gentamicin.
  * Imipenem-Cilastatin ($500\text{ mg IV } 6\text{-hourly}$) or Meropenem ($1\text{ g IV } 8\text{-hourly}$).
* **Therapy Duration:** Parenteral antibiotics are continued until the patient remains completely afebrile and asymptomatic for at least $24\text{-}48\text{ hours}$, followed by tailored oral antibiotics for $10\text{-}14\text{ days}$.
### Stepwise Grade-Based Management
#### 1. Grade-I Management (Infection Limited to Uterus)
* **Medical Therapy:** Parenteral antibiotics, analgesics, and supportive fluids.
* **Evacuation of the Uterus:**
  * *Timing:* The uterus contains infected, devitalized retained products of conception which must be removed to clear the septic nidus. Suction evacuation / gentle curettage is undertaken **within 24 hours** after therapeutic antibiotic coverage is established.
  * *Emergency Exception:* If the patient presents with **torrential / excessive bleeding**, immediate gentle uterine evacuation is carried out under parenteral antibiotic coverage without waiting for the 24-hour interval.
  * *Technique:* Gentle procedure using a Karman suction cannula or blunt ovum forceps; avoid vigorous sharp curettage to prevent uterine perforation and secondary synechiae formation.
#### 2. Grade-II Management (Spread to Adnexa / Parametrium)
* **Intensive Medical Therapy:** Standard triple IV antibiotics, blood component therapy to correct anemia, and fluid maintenance.
* **Evacuation of the Uterus:**
  * In contrast to Grade I, uterine evacuation is **withheld for at least 48 hours** until high-dose parenteral antibiotics localize the pelvic cellulitis and the fever settles.
  * *Exception:* In the presence of brisk, uncontrollable uterine hemorrhage, emergency gentle evacuation is mandatory regardless of time intervals.
* **Drainage of Pelvic Abscess (Posterior Colpotomy):**
  * If infection suppurates in the pouch of Douglas (indicated by swinging spikes of fever, rectal tenesmus, loose mucous stools, and a soft, boggy, bulging mass felt per vaginam in the posterior fornix), surgical drainage is required.
  * Procedure: A transverse incision is placed through the posterior vaginal fornix into the pouch of Douglas (posterior colpotomy), the cavity is explored bluntly, pus is evacuated, and a corrugated drain is maintained for $24\text{-}48\text{ hours}$. Ultrasound-guided percutaneous or transvaginal needle aspiration serves as an effective alternative.
#### 3. Grade-III Management (Generalized Sepsis, Peritonitis, Shock, Organ Failure)
Managed in an Intensive Care Unit (ICU) through multidisciplinary care.
##### A. Hemodynamic & [[Septic Shock]] Support
* **Fluid Loading:** Guided by central venous pressure monitoring ($8\text{-}12\text{ cm H}_2\text{O}$).
* **Vasopressors / Inotropes:** If mean arterial pressure remains $< 65\text{ mmHg}$ despite adequate fluid resuscitation:
  * *Norepinephrine:* First-line vasopressor ($0.05\text{-}0.5\ \mu\text{g/kg/min}$).
  * *Dopamine or Dobutamine:* Added if concurrent septic myocardial depression occurs.
* **Corticosteroids:** Hydrocortisone $50\text{ mg/kg}$ or $200\text{-}300\text{ mg/day}$ in divided doses is reserved for refractory septic shock with suspected relative adrenal insufficiency (CIRCI).
##### B. Indications for Active Surgical Laparotomy / Laparoscopy
Emergency abdominal exploration is indicated in the presence of:
1. Documented or suspected uterine perforation with visceral (bowel/bladder) trauma.
2. Intra-abdominal foreign body confirmed by sonography or plain radiography.
3. Unresponsive, generalized purulent peritonitis.
4. Ruptured tubo-ovarian abscess or intra-abdominal pus collections not drainable by colpotomy.
5. Refractory septic shock or persistent anuria failing aggressive medical therapy.
6. Gas gangrene or uterine myonecrosis: Uterus infected with *Clostridium perfringens* or *Group A Streptococcus* displaying extensive gas infiltration, crepitus, or gangrene.
7. Uterus too large (gestational size $> 16\text{ weeks}$) for safe transvaginal evacuation.
##### C. Surgical Procedures Performed
- Evacuation of the Uterus
	*   **Timing**: As the abortion is often incomplete, evacuation of the retained products of conception (ERCP) should be performed at a convenient time once initial resuscitation is underway.
	*   **Early Abortion**: [[Dilatation and evacuation]] is carried out under appropriate analgesia or general anesthesia.
	*   **Late Abortion**: The uterus is evacuated under general anesthesia, and the products are carefully removed using ovum forceps or a blunt curette.
	*   **[[Dilatation and curettage]]**: This operation may be performed subsequently to remove any remaining bits of tissue left behind. 
	*   **Pathology confirmation**: All removed materials must be subjected to a strict histological examination.
* **Repair vs. Resection:** Suture of simple uterine perforations, repair or resection-anastomosis of injured bowel loops, and copious peritoneal lavage with warm saline.
* **Subtotal or Total [[Hysterectomy]] with Bilateral Salpingo-Oophorectomy:**
	* Life-saving intervention performed when the uterus is shattered, necrotic, riddled with multiple microabscesses, or gangrenous (*Clostridium* gas gangrene / *S. pyogenes* myonecrosis).
	* In young patients with localized adnexal pathology, uninvolved ovaries are conserved where feasible.
##### D. Management of Systemic Organ Failures
* **Acute Kidney Injury (AKI):**
  * Fluid titration based on volume status; maintain diuresis with judicious crystalloids.
  * *Indications for Hemodialysis / Peritoneal Dialysis:* Hyperkalemia ($\text{K}^+ > 6.5\text{ mEq/L}$), severe metabolic acidosis ($\text{HCO}_3^- < 13\text{ mEq/L}$), blood urea nitrogen $> 120\text{ mg/dL}$ (urea $> 150\text{ mg/dL}$), refractory pulmonary edema, or clinical signs of uremic encephalopathy/pericarditis.
* **Disseminated Intravascular Coagulation (DIC):**
  * Principle: Eradicate the septic uterine source while replenishing consumed blood components.
  * *Fresh Frozen Plasma (FFP):* $10\text{-}15\text{ mL/kg}$ given if $\text{PT/aPTT} > 1.5$ times control or plasma fibrinogen $< 100\text{ mg/dL}$.
  * *Platelet Concentrates:* Transfused if active bleeding is present with platelet counts $< 50,000/\mu\text{L}$.
  * *Cryoprecipitate:* Preferred to rapidly replenish fibrinogen levels.
* **Acute Respiratory Distress Syndrome (ARDS):**
  * Early mechanical ventilation utilizing lung-protective strategies (low tidal volume $6\text{ mL/kg}$ and positive end-expiratory pressure, PEEP) to prevent barotrauma and maintain $\text{SaO}_2 \ge 92\text{\%}$.
### Prevention
Preventing septic abortion heavily relies on systemic healthcare improvements and safe clinical practices:
1.  **[[Family Planning]]**: Boosting family planning acceptance in order to curb the prevalence of unwanted pregnancies.
2.  **Safe Abortion Services**: Rigid enforcement of legalized abortion in practice to curb the prevalence of unsafe, clandestine abortions.
3.  **Education and Motivation**: Extension of healthcare facilities and community education are *sine qua non* to realizing the benefits of safe reproductive care.
4.  **Aseptic Technique**: Strict adherence to antiseptic and aseptic precautions during all internal examinations or operations regarding spontaneous abortions.
5.  **Postabortion Care Services**: Ensuring that every procedure is followed by proper postabortion care services, which can prevent virtually all severe complications associated with unsafe procedures. 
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
