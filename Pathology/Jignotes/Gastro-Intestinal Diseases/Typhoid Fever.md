---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 600
---
# Enteric Fever (Typhoid & Paratyphoid Fever)

**Enteric fever** is a systemic, acute, life-threatening infectious disease that encompasses both **typhoid fever** (caused by _Salmonella enterica_ serovar Typhi) and **paratyphoid fever** (caused by _Salmonella enterica_ serovar Paratyphi A, B, and C). Humans are the only natural reservoir and host for these pathogens. Transmission occurs strictly via the feco-oral or urine-oral route through the ingestion of contaminated food or water.

---

## 1. Etiology and Morphology

- **Historical Discovery:** _Salmonella Typhi_ was first observed by Eberth (1880) and cultured by Gaffky (1884), historically designated as the **Eberth-Gaffky bacillus**. The genus _Salmonella_ was named after Daniel Elmer Salmon.
- **Gram Stain and Shape:** They are Gram-negative, non-acid fast, non-sporing, and unencapsulated bacilli measuring \(1-3\ \mu\text{m} \times 0.5\ \mu\text{m}\).
- **Motility:** They are highly motile with **peritrichous flagella** (except for _S._ Gallinarum and _S._ Pullorum, which are non-motile).
- **Capsule:** Fresh clinical isolates of _S._ Typhi possess a surface polysaccharide envelope known as the **Vi antigen** (virulence antigen) enveloping the somatic cell wall.
- **Taxonomic Classification:** The genus _Salmonella_ is divided into two species:
    
    1. _Salmonella enterica_ (divided into six subspecies: _enterica_, _salamae_, _arizonae_, _diarizonae_, _houtenae_, and _indica_).
    2. _Salmonella bongori_.
    
    - _Note:_ _S._ Typhi belongs to _Salmonella enterica_ subspecies _enterica_ (Subspecies I).

---

## 2. Antigenic Structure of Salmonella

The serotyping of Salmonella is historically based on the **Kauffmann-White Scheme**, which categorizes strains into groups based on somatic (O) antigens and further into serotypes based on flagellar (H) antigens.

```mermaid
graph TD
    %% 1. Define the structural hierarchy
    Title["S. Typhi Antigenic Structure"]
    
    Title --> O["<b>O (Somatic) Antigen</b><br>• Lipopolysaccharide<br>• Heat-Stable<br>• Chalky, granular clumping in Felix tubes"]
    Title --> H["<b>H (Flagellar) Antigen</b><br>• Flagellin protein<br>• Heat-Labile<br>• Loose, fluffy, cotton-wool clumping in Dreyer"]
    Title --> Vi["<b>Vi (Capsular) Antigen</b><br>• Surface polysaccharide<br>• Heat-Labile<br>• Masks O-antigen (V-form)"]

    %% 2. Apply cosmetic styles at the end
    style Title fill:#f4f4f4,stroke:#333,stroke-width:2px;
    style O fill:#e6f2ff,stroke:#0066cc,stroke-width:1px;
    style H fill:#eafaf1,stroke:#27ae60,stroke-width:1px;
    style Vi fill:#fef9e7,stroke:#f39c12,stroke-width:1px;
```

### Somatic (O) Antigen

- **Biochemical Nature:** Phospholipid-protein-lipopolysaccharide complex of the cell wall.
- **Stability:** Heat-stable and alcohol-stable; resistant to boiling, alcohol, and weak acids.
- **Agglutination Pattern:** Granular, compact, chalky clumping that settles at the bottom of the tube (Felix tube).
- **Immunogenicity:** Less immunogenic; induces predominantly IgM antibodies (TO titers).

### Flagellar (H) Antigen

- **Biochemical Nature:** Flagellin protein.
- **Stability:** Heat-labile and alcohol-labile; inactivated by boiling or alcohol/acids, but stable in 0.1% formalin.
- **Agglutination Pattern:** Large, loose, fluffy, cotton-wool-like clumps that settle rapidly (Dreyer's tube).
- **Genotypic Phases:** Exists in two alternative phases (Phase 1/2) in diphasic strains, but **S. Typhi is monophasic** (only Phase 1, flagellar antigen 'd').

### Virulence/Capsular (Vi) Antigen

- **Biochemical Nature:** Capsular surface homopolymer of N-acetylgalactosaminuronic acid.
- **Stability:** Heat-labile; destroyed by boiling or heating at 60 °C for 1 hour, or by 1 N HCl and 0.5 N NaOH.
- **Pathogenesis:** Acts as a virulence factor by inhibiting phagocytosis and resisting complement-mediated lysis.
- **Masking Effect:** Excess Vi antigen masks the somatic O antigen, rendering fresh isolates inagglutinable by O-antiserum (V forms). Removing Vi antigen by boiling for 20 minutes exposes the underlying O antigen.
- **Diagnostics:** Antibody detection is not useful in acute typhoid (low titers), but persistent Vi antibodies signify the **typhoid carrier state**.

---

## 3. Antigenic Variations in Salmonella

|Variation Type|Phenotypic/Genotypic Switch|Mechanism/Culture Conditions|Diagnostic/Clinical Relevance|
|:--|:--|:--|:--|
|**S-R Variation**|Smooth to Rough colony switch.|Mutation causing loss of the O-antigen side chains from lipopolysaccharide (LPS).|Rough strains are avirulent, autoagglutinable in saline, and cannot be used for serotyping. Prevented by storage on Dorset's egg media.|
|**H-O Variation**|Loss of flagella (Motile \(\rightarrow\) Non-motile).|• Temporary: Growing on 1 : 800 phenol agar inhibits flagellar development.• Permanent: Mutation (e.g., S. Typhi 901-O strain used for Widal O antigen).|Highly motile flagellated bacteria can be selected and revived from mixed cultures using a **Craigie's Tube**.|
|**Phase Variation**|Swaps expression between Phase 1 (specific) and Phase 2 (group) flagellar antigens.|Driven by DNA inversion of flagellar promoter genes.|To isolate the suppressed phase in diphasic strains, pass the culture through a Craigie's tube containing antiserum to the dominant phase.|
|**V-W Variation**|Loss of Vi antigen envelope (V form \(\rightarrow\) VW form \(\rightarrow\) W form).|Lost upon serial subculture on artificial media.|V-forms are agglutinated by Vi-antiserum (O-masked). W-forms are agglutinated by O-antiserum (Vi-lost). VW-forms are agglutinated by both.|

---

## 4. Pathogenesis of Enteric Fever

The clinical expression of enteric fever requires a step-by-step sequence of systemic invasion, evasion of host defenses, and secondary localization.

1. **Gastric Acid Bypass & Intestinal Entry:** The bacilli survive gastric acidity (enhanced in patients with achlorhydria or antacid use). They reach the distal ileum and attach to the microvilli of **M cells** overlying the **Peyer's patches**.
2. **Bacteria-Mediated Endocytosis (BME):** S. Typhi utilizes its **Type III Secretion System-1 (T3SS-1)** (encoded on Salmonella Pathogenicity Island-1 / SPI-1) to inject effector proteins, reorganizing the actin cytoskeleton and creating membrane ruffles that engulf the bacteria.
3. **Intracellular Macrophage Survival:** In the submucosa, they are phagocytosed by macrophages. S. Typhi resists phagolysosomal fusion and lysosomal enzymes by utilizing the **PhoP/PhoQ regulatory system** and its **T3SS-2** (SPI-2) to remodel the phagosome (Salmonella-containing vacuole).
4. **Primary Bacteremia & Seeding:** Intracellular bacilli travel through lymphatics to the mesenteric lymph nodes, entering the bloodstream via the thoracic duct (causing a transient **primary bacteremia**). They seed the reticuloendothelial system (RES)—specifically the **liver, spleen, bone marrow, and gallbladder**.
5. **Secondary Bacteremia & Clinical Onset:** Following active multiplication within these organs, a massive **secondary bacteremia** occurs. This phase marks the formal onset of clinical symptoms.
6. **Biliary Multiplication & Re-entry:** Salmonella multiplies abundantly in the gallbladder because bile is an excellent growth medium. The bacilli form biofilms on gallstones and are continuously excreted back into the intestinal lumen. These excreted bacilli re-invade the previously sensitized Peyer's patches, triggering intense inflammatory necrosis, sloughing, and ulceration.

---

## 5. Pathology & Morphologic Features

### Intestinal Lesions (Peyer's Patch Pathology)

- **Location:** The **terminal ileum** is the most common site, though lesions may extend to the jejunum and colon.
- **Typhoid Ulcers:** The necrosed mucosa sloughs off, leaving behind characteristic **oval, longitudinal typhoid ulcers**.
- **Orientation:** The **long axis of typhoid ulcers is parallel to the long axis of the bowel** because Peyer's patches are aligned longitudinally. _(Contrast: Tuberculous ulcers are transverse, oriented perpendicular to the long axis of the bowel)_.
- **Healing:** Healing occurs with minimal to no significant fibrosis; hence, **fibrous stenosis or strictures do not occur** in healed typhoid lesions.

### Histopathology (The Mononuclear Response)

- **Infiltration:** Marked hyperemia, edema, and cellular proliferation consisting of lymphocytes, plasma cells, and **phagocytic histiocytes** (macrophages).
- **Erythrophagocytosis:** These large, active histiocytes (called **Mallory cells** or "typhoid cells") characteristically engulf erythrocytes, platelets, and necrotic cellular debris.
- **Neutropenic Infiltrate:** Despite being an acute bacterial infection, **neutrophils are characteristically absent** from the inflammatory infiltrate. This corresponds directly to the peripheral **neutropenia and leukopenia**.

>[!Warning] Diagram alert: 
>Microscopic histopathology of terminal ileum showing lymphocytes plasma cells and large mallory histiocytes containing ingested erythrocytes demonstrating erythrophagocytosis

### Extraintestinal Histopathology
- **Liver:** Shows focal hepatocyte necrosis with parenchymal replacement by macrophage aggregates called **"typhoid nodules"**.
- **Gallbladder:** Acute or chronic **typhoid cholecystitis**.
- **Mesenteric Lymph Nodes:** Reveal hemorrhagic lymphadenitis.
- **Spleen:** Splenomegaly with splenic reactive hyperplasia.
- **Skeletal Muscle:** Zenker's degeneration, typically affecting the **rectus abdominis** muscle.

---

## 6. Clinical Manifestations

Untreated enteric fever classically runs a prolonged four-week course with insidious onset.

### Week-by-Week Progression

- **First Week (Invasive Phase):**
    - Gradual **step-ladder pattern fever** (temperature rises in steps for 4-5 days with chills, reaching a high plateau). _(Note: Not commonly seen in children)_.
    - Severe frontal headache, body ache, myalgia, sore throat, and epistaxis.
    - **Relative bradycardia** (pulse rate slower than expected for the height of fever), dicrotic pulse.
    - Dry, heavily **coated tongue with red margins**.
    - Constipation (in adults) or prominent early diarrhea and vomiting (in children).
- **Second Week (Reticuloendothelial Phase):**
    - Remittent high fever persists continuously.
    - **Rose Spots:** A faint, salmon-colored, blanching, maculopapular rash (\(2-3\ \text{mm}\) size) appears on the trunk, chest, and upper abdomen in crops around days 7-10. Fades on pressure and resolves in 2-5 days. Extremely difficult to visualize in dark skin.
    - Soft, tender **splenomegaly and hepatomegaly** develop.
    - Abdominal distension, tenderness in the right iliac fossa, and watery **"pea soup" diarrhea**.
- **Third Week (Complication Phase):**
    - Extreme toxemia, exhaustion, dehydration, and a profound **"typhoid state"**.
    - CNS complications: **"coma vigil"** (patient lies awake with open eyes but is completely oblivious to the surroundings) or **"muttering delirium"**.
    - **Surgical Emergencies:** Severe intestinal hemorrhage and **terminal ileal perforation** occur during this week due to the sloughing of necrotic Peyer's patches.
- **Fourth Week (Defervescence or Relapse):**
    - Fever declines by lysis over several days.
    - Relapse occurs in 15-20% of treated cases after an afebrile period of 7-10 days.
    - 2-5% of cases progress to become chronic asymptomatic carriers.

---

## 7. Laboratory Diagnosis

### The "BASU" Diagnostic Timeline Mnemonic

This clinical mnemonic maps the diagnostic specimen of choice to the week of fever:

\[ \text{1st Week: }\textbf{B}\text{lood Culture} \rightarrow \text{2nd Week: }\textbf{A}\text{ntibody (Widal)} \rightarrow \text{3rd Week: }\textbf{S}\text{tool Culture} \rightarrow \text{4th Week: }\textbf{U}\text{rine Culture} \]

---

### I. Culture Isolation (Gold Standard)

#### 1. Blood Culture (1st Week)
- **Sensitivity:** Highest in the first week (\(>90%\)), declining to 75% in the second week, 60% in the third week, and 25% in the fourth week.
- **Media:** Brain Heart Infusion (BHI) broth or **Castaneda's Biphasic Medium**. Biphasic media contains both a solid agar slant and liquid broth in one bottle; tilting the bottle inoculates the slant, minimizing contamination risks.
- **Dilution:** Blood must be diluted **1:5 to 1:10** in the broth to overcome natural bactericidal substances and complement present in the host's blood.
- **Anticoagulant:** **Sodium polyanethol sulfonate (SPS)** or **Liquoid** is added to prevent clotting and counteract the blood's bactericidal action.

#### 2. Clot Culture
- **Procedure:** Blood is centrifuged, the serum is used for Widal serology, and the clot is digested with **streptokinase (100 units/mL)** and cultured in bile broth.
- **Advantage:** Lysis of the clot by streptokinase releases trapped bacilli, providing a higher isolation rate than standard blood culture.

#### 3. Bone Marrow Culture
- **Clinical Value:** Highly sensitive (80-95%) and remains positive even after antibiotic therapy has been started or late in the disease when bacteremia has cleared.

#### 4. Stool and Urine Culture (3rd and 4th Weeks)

- **Indication:** Diagnostic late in the disease or for screening carriers.
- **Enrichment Media:** Selenite F broth or Tetrathionate broth.
- **Selective Solid Media:**
    - **MacConkey Agar:** Non-Lactose Fermenting (NLF) colonies appear pale and translucent.
    - **Deoxycholate Citrate Agar (DCA):** Pale colonies with a black center($H_2S$)
    - **Xylose Lysine Deoxycholate (XLD) Agar:** Red colonies with a black center due to \(H_2S\) production.
    - **Wilson Blair's Bismuth Sulfite Medium:** S. Typhi produces characteristic **jet-black colonies with a metallic sheen** due to ($H_2S$) production. S. Paratyphi A produces green colonies (no ($H_2S$)).

---

### II. Serological Methods (Widal Test)

The **Widal test** is a tube agglutination test discovered by Fernand Widal in 1896. It detects and quantifies serum O (somatic) and H (flagellar) antibodies against S. Typhi (TO, TH) and S. Paratyphi (AH, BH).

#### Agglutination Patterns

>[!Warning] Diagram alert: 
>Representation of positive Widal test tubes demonstrating granular chalky disk like deposit at the bottom of the Felix tube for O somatic agglutination and loose fluffy cotton wool like clumps in Dreyer's tube for H flagellar agglutination
![Widal and Dreyer's Tube](https://i.pinimg.com/736x/02/e5/69/02e569010605d71f9a1929ebaace3f63.jpg)

|Antigen Type|Tube Type|Agglutination Appearance|Diagnostic Sign|
|:--|:--|:--|:--|
|**O Antigen (Somatic)**|**Felix Tube** (short, round-bottomed).|Granular, compact, chalky disc-like carpet at the bottom of the tube.|TO antibodies rise early, disappear early; indicates active/recent infection.|
|**H Antigen (Flagellar)**|**Dreyer's Tube** (narrow, conical-bottomed).|Large, loose, fluffy, cotton-wool-like clumps.|TH antibodies rise late, persist long; indicates past infection/vaccination or active phase.|

#### Interpretation & Cut-offs in India

- A single test is difficult to interpret due to baseline exposure. A **fourfold or greater rise in antibody titers** in paired sera taken 7-10 days apart is diagnostic.
- In endemic regions (e.g., India), diagnostic cut-off values for a single test are typically:
    - **TO Titer:** \(\ge 1:80\) or \(\ge 1:100\)
    - **TH Titer:** \(\ge 1:160\) or \(\ge 1:200\)

#### Diagnostic Fallacies of Widal

1. **Anamnestic Response:** A transient, non-specific rise in TH or other H titers during unrelated febrile illnesses (such as malaria, dengue, or typhus) in individuals with a history of enteric fever or vaccination.
2. **Prior Vaccination:** TAB vaccination elevates TO and TH titers to all serotypes.
3. **Prozone Phenomenon:** Extremely high antibody concentrations inhibit agglutination in lower dilutions, leading to false negatives. Resolved by serial dilution of the serum.
4. **Antibiotic Blunting:** Early treatment with chloramphenicol or other antibiotics halts the antibody response, leading to low or absent titers.

---

### III. Newer Diagnostic Tests

- **Typhidot / Typhidot-M:** ELISA detecting IgM and IgG antibodies against the \(50\text{ kDa}\) outer membrane protein (OMP) of S. Typhi. **Typhidot-M** selectively inactivates IgG in the serum to specifically detect only IgM, making it highly specific for acute infection.
- **IDL Tubex:** A rapid test that detects IgM antibodies against the O9 somatic antigen.
- **Coagglutination Test:** Utilizes formalin-stabilized _Staphylococcus aureus_ (Cowan I strain containing Protein A) coated with anti-S. Typhi antibody. Mixing it with patient serum containing S. Typhi antigens produces visible agglutination. This test is rapid but positive only in the first week.

---

## 8. Typhoid Carriers

A **typhoid carrier** is an asymptomatic individual who continues to excrete _Salmonella_ Typhi in stool or urine for **more than one year** after an acute clinical attack or subclinical infection.

### Pathophysiological Classification

1. **Fecal Carriers (Most Common):** S. Typhi multiplies in the **gallbladder** and biliary tract and is excreted in the feces. The bacilli form biofilms on gallstones, where they remain protected from host defense and antibiotic penetration.
2. **Urinary Carriers (Rare):** S. Typhi multiplies in the kidney pelvis and is excreted in the urine. This is highly associated with structural abnormalities of the urinary tract or co-existing _Schistosoma haematobium_ infection of the bladder.

### Epidemiological Profile & Risk Factors

- **Gender:** Fecal carriage is **three times more common in females** than males, correlating with the higher incidence of cholelithiasis (gallstones) and biliary abnormalities in women.
- **Reservoir:** Carriers are the primary reservoir maintaining endemicity in developing countries. Food handlers and cooks who are carriers are exceptionally dangerous (e.g., **"Typhoid Mary"** / Mary Mallon).

### Screening & Diagnosis

- **Vi Antibody Detection:** Screening of suspect populations (e.g., food handlers) is done by detecting serum **Vi antibodies**. A titer of \(\ge 1:10\) is highly suggestive of the carrier state.
- **Confirmation:** Definitive diagnosis must be confirmed by multiple, weekly stool, urine, or duodenal aspirate/bile cultures.

### Treatment of Carrier State

- **Medical Management:**
    - **First-line:** **Ciprofloxacin** (\(750\text{ mg}\) PO twice daily) for **4 weeks**.
    - **Alternative:** **Ampicillin** or **Amoxicillin** (\(4-6\text{ g/day}\) in divided doses) plus **Probenecid** (\(2\text{ g/day}\)) for **6 weeks**. Probenecid decreases renal excretion of amoxicillin, maintaining high systemic and biliary levels.
- **Surgical Management:**
    - In patients with documented gallstones, medical therapy alone fails because the bacilli reside inside the stones.
    - **Cholecystectomy** combined with a course of ampicillin is the most successful therapy, achieving an 80-85% cure rate.
    - _Nephrectomy_ may be indicated in refractory urinary carriers with unilateral kidney disease.

---

## 9. Radiological Signs in Typhoid Complications

Radiological investigations are essential for diagnosing, monitoring, and managing the severe, localized structural complications of typhoid fever, which typically manifest in the late phases of the disease.

### I. Imaging of Intestinal Perforation (Pneumoperitoneum)

Intestinal perforation is a catastrophic abdominal emergency resulting from the transmural necrosis and sloughing of the hyperplastic Peyer's patches in the distal terminal ileum. This complication classically occurs during the **third week of illness**.

#### Plain Radiography (First-Line Diagnostic Strategy)

- **Erect Chest X-ray (CXR) or Erect Abdomen X-ray:** The ideal screening modality. It can detect as little as \(10-20\text{ mL}\) of free intraperitoneal air.
- **Sensitivity:** Free gas under the diaphragm is visualized in **70% of patients** presenting with hollow viscus perforation.
- **Left Lateral Decubitus View:** Indicated if the patient is critically ill, exhausted, or in toxic shock and cannot stand. The patient must lie on their left side for at least **10 minutes prior to exposure** to allow free gas to rise and collect against the lateral abdominal wall/liver margin.

>[!Warning] Diagram alert: 
>Plain abdominal radiograph in the upright position showing the crescentic translucent shadow of free air under the right hemidiaphragm
![Air Gap under Diaphragm](https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT4oJet_wf9VAyVVNopizyEf3MbwSVh60kDoGNvk79HfUVW-ABETbAzbtBC&s=10)
#### Key Classical Radiographic Signs of Pneumoperitoneum

When free air escapes from the perforated typhoid ulcer into the peritoneal cavity, it outlines various intra-abdominal structures, producing several pathognomonic radiological signs:

1. **Cupola Sign:** A crescent-shaped, transverse radiolucency (black shadow) seen under the central tendon of the diaphragm. It represents free air accumulating directly under the diaphragmatic domes in the upright position.
2. **Rigler's Sign (Double Wall Sign):** Both the inner mucosal lining and the outer serosal surface of the bowel wall are clearly outlined and visible. Normally, only the inner wall is visible (outlined by intraluminal gas). In perforation, free gas in the peritoneal cavity outlines the outer serosal wall.
3. **Inverted V Sign (Falciform Ligament Sign):** A sharp, inverted V-shaped radiolucency in the upper right quadrant. It is produced when free air accumulates on both sides of the falciform ligament of the liver, highlighting its anatomical outline.
4. **Football Sign:** A large, oval radiolucency in the center of the abdomen on a supine film. It represents a massive collection of free air directly beneath the anterior abdominal wall.
5. **Triangle Sign:** A small, triangular collection of gas seen between three adjacent loops of bowel. It is formed when free air gets trapped in the small triangular recesses between the outer margins of neighboring intestinal loops.
6. **Doge's Cap Sign:** An eccentric, triangular gas shadow located in the right upper quadrant. It represents free air trapped specifically within Morison's pouch (the hepatorenal recess).
7. **Liver/GB Edge Sign:** A sharp, crisp outline of the liver edge and the outer serosal surface of the gallbladder. It is produced by free air lining the inferior margin of the liver and the gallbladder fossa.

#### Absolute Contraindication of Barium Contrast

If a typhoid bowel perforation or leak is suspected, **the use of Barium Sulfate contrast is absolutely contraindicated**.

- **Mechanism of Danger:** If barium leaks through the perforated terminal ileal wall into the peritoneal cavity, it induces severe, progressive, and frequently fatal **chemical peritonitis**.
- **Alternative:** If contrast imaging is necessary to differentiate mechanical obstruction from paralytic ileus, a water-soluble iodinated contrast agent (such as dilute **Gastrografin**) may be administered with caution.

#### Radiographic Mimics (Pseudopneumoperitoneum)

The clinician must differentiate true pneumoperitoneum from normal variants or alternative pathologies:

- **Chilaiditi's Syndrome:** A harmless, asymptomatic congenital anomaly where a loop of the large colon (typically transverse colon) is transposed in front of or above the liver, beneath the right hemidiaphragm. On X-ray, the colonic haustrations within this transposed loop can mimic free subdiaphragmatic gas.
- **Subdiaphragmatic/Omental Fat:** Normal anatomical fat pads beneath the diaphragm can cast a relative radiolucency that mimics a small pocket of free gas.
- **Subpulmonary Pneumothorax:** Air trapped in the pleural space beneath the lung base can mimic free abdominal gas; it is differentiated by the lack of visceral outline below the diaphragm.
- **Gas-Forming Subphrenic Abscess:** A localized subphrenic collection containing gas produced by anaerobic microbes (such as _Clostridium welchii_) can produce a localized air-fluid level.

---

### II. Imaging of Typhoid Osteomyelitis

S. Typhi can hematogenously seed bone tissue during the secondary bacteremia phase, leading to metastatic osteomyelitis. It is a rare, late-stage complication that can occur months or years after the primary febrile illness.

- **Location:** Typically involves the long bones (femur, tibia) or the spine (spondylodiscitis).
- **Plain X-ray Findings:**
    - Unlike standard acute pyogenic osteomyelitis (which triggers aggressive, dense periosteal reactions and massive bone destruction), typhoid osteomyelitis typically **runs a very mild, indolent course**.
    - It is characterized radiologically by **poor reactive bone/periosteal reaction**.
    - Shows a well-demarcated, localized osteolytic cavity or rarefaction in the bone with minimal surrounding sclerosis.

---

### III. Auxiliary Imaging Modalities in Enteric Fever

#### Abdominal Ultrasonography (USG)

- **Gallbladder Assessment (Carrier State):** S. Typhi preferentially colonizes and localizes within the gallbladder, especially in patients with pre-existing cholelithiasis (gallstones), where the bacilli form protective biofilms. USG is the primary modality to detect gallstones (seen as mobile, hyper-echogenic structures with posterior acoustic shadowing) and gallbladder wall thickening indicating typhoid cholecystitis.
- **Peritonitis & Collections:** In cases of perforation, USG can detect free peritoneal fluid (hemoperitoneum or purulent ascites) in recesses like Morison's pouch.
- **Ileocecal Hyperplasia:** May show concentric, uniform mucosal/mural thickening of the terminal ileum and cecum, occasionally mimicking a "pseudokidney sign".

#### Computed Tomography (CT) Scan of the Abdomen

- **Role:** CT is the gold standard for defining the exact site of perforation, evaluating the extent of diffuse peritonitis, and identifying localized intra-abdominal abscesses (such as subphrenic or pelvic collections).
- **Key CT Findings:**
    - Minute bubbles of free extraluminal air (pneumoperitoneum).
    - Segmental colonic or ileal wall thickening with mural stranding.
    - Loculated fluid collections with a thick, enhancing rim (abscesses).
    - Disruption of the bowel wall at the exact site of the perforated Peyer's patch.

---

## 10. Medical Management of Enteric Fever

### I. Uncomplicated Enteric Fever

- **Empirical Drug of Choice:** **Ceftriaxone** (\(1-2\text{ g/day}\) IV for 7-14 days) or oral **Cefixime** (\(15-20\text{ mg/kg/day}\) for 14 days).
- **Second-line Oral Therapy:** **Azithromycin** (\(1\text{ g/day}\) PO for 5 days). Azithromycin is highly effective against strains with reduced susceptibility to fluoroquinolones.
- **Fully Susceptible Strains:** **Ciprofloxacin** (\(500\text{ mg}\) PO twice daily for 5-7 days) or **Amoxicillin** (\(1\text{ g}\) PO three times daily for 14 days).

### II. Multidrug-Resistant (MDR) & Nalidixic Acid-Resistant (NAR) Enteric Fever

- **Definitions:**
    - **MDR S. Typhi:** Resistant to the traditional first-line drugs: chloramphenicol, ampicillin, and co-trimoxazole.
    - **NAR / Decreased Susceptibility to Ciprofloxacin (DSC):** Strains showing resistance to nalidixic acid and reduced susceptibility to ciprofloxacin (MIC \(>0.125\ \mu\text{g/mL}\)).
- **Therapy:**
    - Fluoroquinolones must not be used empirically for DSC/NAR strains due to high rates of clinical treatment failure.
    - Patients are treated with parenteral **Ceftriaxone** (\(2\text{ g/day}\) IV for 10-14 days) or oral **Azithromycin** (\(1\text{ g/day}\) PO for 5 days).
    - In outbreaks of ceftriaxone-resistant S. Typhi (e.g., the plasmid-mediated ESBL/AmpC H58 clone outbreak in Pakistan), **carbapenems** (e.g., **Meropenem** \(1\text{ g}\) IV every 8 hours for 10-14 days) are the drugs of choice.

### III. Complicated Enteric Fever (Severe Encephalopathy / Shock)

- **Adjunctive Steroid Therapy:** Indicated in patients presenting with profound toxemia, shock, or severe altered sensorium (coma vigil).
- **Regimen:** High-dose **Dexamethasone** (an initial loading dose of \(3\text{ mg/kg}\) IV, followed by eight doses of \(1\text{ mg/kg}\) IV every 6 hours for a total of 48 hours). This significantly reduces mortality without increasing the rate of intestinal perforation or hemorrhage.

---

## 11. Prophylaxis and Vaccination

| Vaccine Type                                 | Composition                                                                                                                                                                           | Age Criteria                                               | Administration Schedule                                                                             | Efficacy & Duration                                                              | Contraindications & Remarks                                                                                                            |
| :------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | :--------------------------------------------------------- | :-------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------- |
| **Typhoral** (Oral Live Attenuated)          | Stable, live-attenuated _S._ Typhi strain **Ty21a**, which lacks the UDP-galactose-4-epimerase enzyme (Gal E mutant).                                                                 | Approved only for children **\(>6\text{ years}\)** of age. | One enteric-coated capsule orally on alternate days (Days 1, 3, 5, and 7) taken 1 hour before food. | Provides 50-80% protection for **3-5 years**. Booster recommended every 3 years. | Contraindicated in pregnancy, immunocompromised individuals, and patients taking concurrent antibiotics.                               |
| **Typhim Vi** (Parenteral Vi Polysaccharide) | Purified Vi capsular polysaccharide antigen derived from S. Typhi strain Ty2.                                                                                                         | Approved for children **\(>2\text{ years}\)** of age.      | Single intramuscular (IM) or subcutaneous injection of \(25\ \mu\text{g}\) (\(0.5\text{ mL}\)).     | Provides 55-75% protection for **2-3 years**. Booster recommended every 3 years. | T-cell independent antigen; does not induce immunological memory or booster response. Poorly immunogenic in infants.                   |
| **Typbar TCV** (Typhoid Conjugate Vaccine)   | Vi capsular polysaccharide conjugated to a carrier protein (**Tetanus Toxoid**).                                                                                                      | Approved for infants as young as **6-9 months** of age.    | Single intramuscular (IM) dose of \(0.5\text{ mL}\).                                                | High protective efficacy (\(\ge 82%\)) providing long-term protection.           | Converts T-cell independent Vi polysaccharide into a T-cell dependent antigen, inducing strong immunological memory and herd immunity. |
| **TAB Vaccine** (Killed Whole Cell)          | Heat-killed, phenol-preserved whole cells of _S._ Typhi (\(1000\text{ million/mL}\)), _S._ Paratyphi A (\(750\text{ million/mL}\)), and _S._ Paratyphi B (\(750\text{ million/mL}\)). | Obsolete.                                                  | Two subcutaneous injections at 4-6 weeks interval.                                                  | 60-80% protection for 3 years.                                                   | **No longer in use** globally or in India due to severe local and systemic adverse reactions (high fever, pain, and swelling).         |

---

## 12. Exam-Ready Mnemonic Review

### Mnemonic 1: **"S.A.L.M.O.N."** (Clinical & Pathological Features)

- **S** \($\rightarrow$\) **S**tep-ladder fever & **S**plenomegaly
- **A** \($\rightarrow$\) **A**ntigenic variation (S-R, H-O, Phase, V-W variations)
- **L** \($\rightarrow$\) **L**ongitudinal oval ulcers parallel to the long axis of the terminal ileum
- **M** \($\rightarrow$\) **M**ononuclear infiltration & Mallory cells (erythrophagocytosis)
- **O** \($\rightarrow$\) **O**ral-fecal transmission via contaminated food and water
- **N** \($\rightarrow$\) **N**eutropenia (Leukopenia with relative lymphocytosis)

### Mnemonic 2: **"B.A.S.U."** (Laboratory Diagnosis Timeline)

- **B** ($\rightarrow$) **B**lood Culture (1st Week of fever)
- **A** ($\rightarrow$) **A**ntibody / Widal Test (2nd Week of fever)
- **S** ($\rightarrow$) **S**tool Culture (3rd Week of fever)
- **U** ($\rightarrow$) **U**rine Culture (4th Week of fever)

### Mnemonic 3: **"C.R.I.F.T."** (Classical Signs of Pneumoperitoneum/Perforation)

- **C** ($\rightarrow$) **C**upola Sign
- **R** ($\rightarrow$) **R**igler's Sign
- **I** ($\rightarrow$) **I**nverted V Sign
- **F** ($\rightarrow$) **F**ootball Sign
- **T** ($\rightarrow$) **T**riangle Sign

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
