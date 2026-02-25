<template>
  <div class="engineering-calculator">
    <div class="container">
      <!-- Page Header -->
      <div class="page-header">
        <h1 class="page-title">{{ $t('calc.title') }}</h1>
        <p class="page-subtitle">{{ $t('calc.subtitle') }}</p>
      </div>

      <!-- Tab Navigation -->
      <div class="calculator-tabs">
        <button 
          v-for="tab in tabs" 
          :key="tab.id"
          :class="['tab-button', { 'active': activeTab === tab.id }]"
          @click="activeTab = tab.id"
        >
          <component :is="tab.icon" :size="20" weight="bold" />
          <span>{{ tab.name }}</span>
        </button>
      </div>

      <!-- Tab Content -->
      <div class="tab-content">
        <!-- Structural Tab -->
        <div v-show="activeTab === 'structural'" class="grid-container">
          <!-- Beam Bending -->
          <div class="grid-item">
            <div class="calculator-section">
              <h2>{{ $t('calc.structural.beam.title') }}</h2>
              <p>{{ $t('calc.structural.beam.description') }}</p>
              <div class="form-group">
                <label>{{ $t('calc.structural.beam.span') }} (m):</label>
                <input type="number" v-model.number="beam.span" @input="computeBeam" />
              </div>
              <div class="form-group">
                <label>{{ $t('calc.structural.beam.load') }} (kN):</label>
                <input type="number" v-model.number="beam.load" @input="computeBeam" />
              </div>
              <div class="form-group">
                <label>{{ $t('calc.structural.beam.ixx') }} (m⁴):</label>
                <input type="number" v-model.number="beam.ixx" @input="computeBeam" />
              </div>
              <div class="form-group">
                <label>{{ $t('calc.structural.beam.young') }} (GPa):</label>
                <input type="number" v-model.number="beam.E" @input="computeBeam" />
              </div>
              <div class="results">
                <p>{{ $t('calc.structural.beam.bendingMoment') }}: {{ beam.result.bendingMoment.toFixed(2) }} kNm</p>
                <p>{{ $t('calc.structural.beam.deflection') }}: {{ beam.result.deflection.toFixed(5) }} m</p>
              </div>
            </div>
          </div>

          <!-- Column Buckling -->
          <div class="grid-item">
            <div class="calculator-section">
              <h2>{{ $t('calc.structural.column.title') }}</h2>
              <p>{{ $t('calc.structural.column.description') }}</p>
              <div class="form-group">
                <label>{{ $t('calc.structural.column.length') }} (m):</label>
                <input type="number" v-model.number="column.length" @input="computeColumn" />
              </div>
              <div class="form-group">
                <label>{{ $t('calc.structural.column.ixx') }} (m⁴):</label>
                <input type="number" v-model.number="column.ixx_min" @input="computeColumn" />
              </div>
              <div class="form-group">
                <label>{{ $t('calc.structural.column.young') }} (GPa):</label>
                <input type="number" v-model.number="column.E" @input="computeColumn" />
              </div>
              <div class="results">
                <p>{{ $t('calc.structural.column.criticalLoad') }}: {{ column.result.loadCapacity.toFixed(2) }} kN</p>
              </div>
            </div>
          </div>

          <!-- Truss Analysis -->
          <div class="grid-item">
            <div class="calculator-section">
              <h2>{{ $t('calc.structural.truss.title') }}</h2>
              <p>{{ $t('calc.structural.truss.description') }}</p>
              <div class="form-group">
                <label>{{ $t('calc.structural.truss.span') }} (m):</label>
                <input type="number" v-model.number="truss.span" @input="computeTruss" />
              </div>
              <div class="form-group">
                <label>{{ $t('calc.structural.truss.height') }} (m):</label>
                <input type="number" v-model.number="truss.height" @input="computeTruss" />
              </div>
              <div class="form-group">
                <label>{{ $t('calc.structural.truss.load') }} (kN):</label>
                <input type="number" v-model.number="truss.load" @input="computeTruss" />
              </div>
              <div class="results">
                <p>{{ $t('calc.structural.truss.rafterForce') }}: {{ truss.result.rafterForce.toFixed(2) }} kN</p>
                <p>{{ $t('calc.structural.truss.tieForce') }}: {{ truss.result.tieForce.toFixed(2) }} kN</p>
              </div>
            </div>
          </div>

          <!-- Rebar Estimator -->
          <div class="grid-item large-item">
            <div class="calculator-section">
              <h2>{{ $t('calc.structural.rebar.title') }}</h2>
              
              <h3>{{ $t('calc.structural.rebar.slabProject') }}</h3>
              <p>{{ $t('calc.structural.rebar.slabDescription') }}</p>
              
              <div class="form-row">
                <div class="form-group">
                  <label>{{ $t('calc.structural.rebar.length') }} (m):</label>
                  <input type="number" v-model.number="rebarSlab.length" @input="computeRebarSlab" />
                </div>
                <div class="form-group">
                  <label>{{ $t('calc.structural.rebar.width') }} (m):</label>
                  <input type="number" v-model.number="rebarSlab.width" @input="computeRebarSlab" />
                </div>
              </div>
              
              <div class="form-row">
                <div class="form-group">
                  <label>{{ $t('calc.structural.rebar.clearance') }} (mm):</label>
                  <input type="number" v-model.number="rebarSlab.clearance" @input="computeRebarSlab" />
                </div>
                <div class="form-group">
                  <label>{{ $t('calc.structural.rebar.diameter') }} (mm):</label>
                  <input type="number" v-model.number="rebarSlab.diameter" @input="computeRebarSlab" />
                </div>
              </div>
              
              <div class="form-row">
                <div class="form-group">
                  <label>{{ $t('calc.structural.rebar.spacing') }} (mm):</label>
                  <input type="number" v-model.number="rebarSlab.spacing" @input="computeRebarSlab" />
                </div>
                <div class="form-group">
                  <label>{{ $t('calc.structural.rebar.layers') }}:</label>
                  <input type="number" v-model.number="rebarSlab.layers" @input="computeRebarSlab" />
                </div>
              </div>
              
              <div class="form-group">
                <label>{{ $t('calc.structural.rebar.stockLength') }} (m):</label>
                <input type="number" v-model.number="rebarSlab.stockLength" @input="computeRebarSlab" />
              </div>
              
              <div class="results" v-if="rebarSlab.result.totalLength > 0">
                <p>{{ $t('calc.structural.rebar.totalLength') }}: {{ rebarSlab.result.totalLength.toFixed(2) }} m</p>
                <p>{{ $t('calc.structural.rebar.totalWeight') }}: {{ rebarSlab.result.totalWeight.toFixed(2) }} kg</p>
                <p v-if="rebarSlab.stockLength > 0">{{ $t('calc.structural.rebar.numBars') }}: {{ rebarSlab.result.numBars }}</p>
              </div>

              <h3 class="mt-4">{{ $t('calc.structural.rebar.singleBar') }}</h3>
              <div class="form-row">
                <div class="form-group">
                  <label>{{ $t('calc.structural.rebar.diameter') }} (mm):</label>
                  <input type="number" v-model.number="rebarSingle.diameter" @input="computeRebarSingle" />
                </div>
                <div class="form-group">
                  <label>{{ $t('calc.structural.rebar.barLength') }} (m):</label>
                  <input type="number" v-model.number="rebarSingle.length" @input="computeRebarSingle" />
                </div>
              </div>
              <div class="results" v-if="rebarSingle.result.weight > 0">
                <p>{{ $t('calc.structural.rebar.barWeight') }}: {{ rebarSingle.result.weight.toFixed(2) }} kg</p>
              </div>
            </div>
          </div>
        </div>

        <!-- Estimates & Costs Tab -->
        <div v-show="activeTab === 'estimates'" class="grid-container">
          <!-- Brickwork Estimate -->
          <div class="grid-item">
            <div class="calculator-section">
              <h2>{{ $t('calc.estimates.brickwork.title') }}</h2>
              <div class="form-group">
                <label>{{ $t('calc.estimates.brickwork.wallLength') }} (m):</label>
                <input type="number" v-model.number="brickwork.wallLength" @input="computeBrickwork" />
              </div>
              <div class="form-group">
                <label>{{ $t('calc.estimates.brickwork.wallHeight') }} (m):</label>
                <input type="number" v-model.number="brickwork.wallHeight" @input="computeBrickwork" />
              </div>
              <div class="results">
                <p>{{ $t('calc.estimates.brickwork.numBricks') }}: {{ brickwork.result.numBricks }}</p>
                <p>{{ $t('calc.estimates.brickwork.mortarVolume') }}: {{ brickwork.result.mortarVolume.toFixed(3) }} m³</p>
              </div>
            </div>
          </div>

          <!-- Concrete Mix -->
          <div class="grid-item">
            <div class="calculator-section">
              <h2>{{ $t('calc.estimates.mix.title') }}</h2>
              <div class="form-group">
                <label>{{ $t('calc.estimates.mix.requiredVolume') }} (m³):</label>
                <input type="number" v-model.number="mix.requiredVolume" @input="computeMix" />
              </div>
              <div class="form-group">
                <label>{{ $t('calc.estimates.mix.ratio') }} (C:S:A):</label>
                <div class="ratio-inputs">
                  <input type="number" v-model.number="mix.ratio.cement" @input="computeMix" />
                  <span>:</span>
                  <input type="number" v-model.number="mix.ratio.sand" @input="computeMix" />
                  <span>:</span>
                  <input type="number" v-model.number="mix.ratio.agg" @input="computeMix" />
                </div>
              </div>
              <div class="results">
                <p>{{ $t('calc.estimates.mix.cement') }}: {{ mix.result.cement.toFixed(3) }} m³</p>
                <p>{{ $t('calc.estimates.mix.sand') }}: {{ mix.result.sand.toFixed(3) }} m³</p>
                <p>{{ $t('calc.estimates.mix.aggregate') }}: {{ mix.result.aggregate.toFixed(3) }} m³</p>
              </div>
            </div>
          </div>
        </div>

        <!-- Geotechnical Tab -->
        <div v-show="activeTab === 'geotechnical'" class="grid-container">
          <!-- Bearing Capacity -->
          <div class="grid-item">
            <div class="calculator-section">
              <h2>{{ $t('calc.geo.bearing.title') }}</h2>
              <p>{{ $t('calc.geo.bearing.description') }}</p>
              <div class="form-group">
                <label>{{ $t('calc.geo.bearing.cohesion') }} (kPa):</label>
                <input type="number" v-model.number="geotech.cohesion" @input="computeBearingCapacity" />
              </div>
              <div class="form-group">
                <label>{{ $t('calc.geo.bearing.frictionAngle') }} (°):</label>
                <input type="number" v-model.number="geotech.phi" @input="computeBearingCapacity" />
              </div>
              <div class="form-group">
                <label>{{ $t('calc.geo.bearing.unitWeight') }} (kN/m³):</label>
                <input type="number" v-model.number="geotech.gamma" @input="computeBearingCapacity" />
              </div>
              <div class="form-group">
                <label>{{ $t('calc.geo.bearing.footingWidth') }} (m):</label>
                <input type="number" v-model.number="geotech.footingWidth" @input="computeBearingCapacity" />
              </div>
              <div class="results">
                <p>{{ $t('calc.geo.bearing.qult') }}: {{ geotech.result.q_ult.toFixed(2) }} kPa</p>
              </div>
            </div>
          </div>

          <!-- Soil Settlement -->
          <div class="grid-item">
            <div class="calculator-section">
              <h2>{{ $t('calc.geo.settlement.title') }}</h2>
              <p>{{ $t('calc.geo.settlement.description') }}</p>
              <div class="form-group">
                <label>{{ $t('calc.geo.settlement.load') }} (kN):</label>
                <input type="number" v-model.number="settlement.load" @input="computeSettlement" />
              </div>
              <div class="form-group">
                <label>{{ $t('calc.geo.settlement.area') }} (m²):</label>
                <input type="number" v-model.number="settlement.area" @input="computeSettlement" />
              </div>
              <div class="form-group">
                <label>{{ $t('calc.geo.settlement.depth') }} (m):</label>
                <input type="number" v-model.number="settlement.depth" @input="computeSettlement" />
              </div>
              <div class="form-group">
                <label>{{ $t('calc.geo.settlement.modulus') }} (kPa):</label>
                <input type="number" v-model.number="settlement.E" @input="computeSettlement" />
              </div>
              <div class="results">
                <p>{{ $t('calc.geo.settlement.settlement') }}: {{ settlement.result.settlement.toFixed(4) }} m</p>
              </div>
            </div>
          </div>

          <!-- Earth Pressure -->
          <div class="grid-item">
            <div class="calculator-section">
              <h2>{{ $t('calc.geo.pressure.title') }}</h2>
              <p>{{ $t('calc.geo.pressure.description') }}</p>
              <div class="form-group">
                <label>{{ $t('calc.geo.pressure.gamma') }} (kN/m³):</label>
                <input type="number" v-model.number="earthPressure.gamma" @input="computeEarthPressure" />
              </div>
              <div class="form-group">
                <label>{{ $t('calc.geo.pressure.height') }} (m):</label>
                <input type="number" v-model.number="earthPressure.height" @input="computeEarthPressure" />
              </div>
              <div class="form-group">
                <label>{{ $t('calc.geo.pressure.phi') }} (°):</label>
                <input type="number" v-model.number="earthPressure.phi" @input="computeEarthPressure" />
              </div>
              <div class="results">
                <p>{{ $t('calc.geo.pressure.ka') }}: {{ earthPressure.result.Ka.toFixed(4) }}</p>
                <p>{{ $t('calc.geo.pressure.pa') }}: {{ earthPressure.result.Pa.toFixed(2) }} kN/m</p>
              </div>
            </div>
          </div>
        </div>

        <!-- Topography Tab -->
        <div v-show="activeTab === 'topography'" class="grid-container">
          <!-- Cross Section Area -->
          <div class="grid-item">
            <div class="calculator-section">
              <h2>{{ $t('calc.topo.area.title') }}</h2>
              <p>{{ $t('calc.topo.area.description') }}</p>
              <div class="form-group">
                <label>{{ $t('calc.topo.area.method') }}:</label>
                <select v-model="crossSection.method" @change="computeCrossSection">
                  <option value="average">{{ $t('calc.topo.area.averageEnd') }}</option>
                  <option value="coordinate">{{ $t('calc.topo.area.coordinate') }}</option>
                  <option value="formula">{{ $t('calc.topo.area.sectionFormula') }}</option>
                </select>
              </div>
              <div v-if="crossSection.method === 'average'" class="form-row">
                <div class="form-group">
                  <label>{{ $t('calc.topo.area.left') }} (m):</label>
                  <input type="number" v-model.number="crossSection.left" @input="computeCrossSection" />
                </div>
                <div class="form-group">
                  <label>{{ $t('calc.topo.area.right') }} (m):</label>
                  <input type="number" v-model.number="crossSection.right" @input="computeCrossSection" />
                </div>
              </div>
              <div v-if="crossSection.method === 'average'" class="form-group">
                <label>{{ $t('calc.topo.area.length') }} (m):</label>
                <input type="number" v-model.number="crossSection.length" @input="computeCrossSection" />
              </div>
              <div class="results" v-if="crossSection.result.area > 0">
                <p>{{ $t('calc.topo.area.result') }}: {{ crossSection.result.area.toFixed(2) }} m²</p>
                <p>{{ $t('calc.topo.area.volume') }}: {{ crossSection.result.volume.toFixed(2) }} m³</p>
              </div>
            </div>
          </div>

          <!-- Slope Calculation -->
          <div class="grid-item">
            <div class="calculator-section">
              <h2>{{ $t('calc.topo.slope.title') }}</h2>
              <p>{{ $t('calc.topo.slope.description') }}</p>
              <div class="form-row">
                <div class="form-group">
                  <label>{{ $t('calc.topo.slope.rise') }} (m):</label>
                  <input type="number" v-model.number="slope.rise" @input="computeSlope" />
                </div>
                <div class="form-group">
                  <label>{{ $t('calc.topo.slope.run') }} (m):</label>
                  <input type="number" v-model.number="slope.run" @input="computeSlope" />
                </div>
              </div>
              <div class="results" v-if="slope.result.percent > 0">
                <p>{{ $t('calc.topo.slope.percent') }}: {{ slope.result.percent.toFixed(2) }}%</p>
                <p>{{ $t('calc.topo.slope.degree') }}: {{ slope.result.degree.toFixed(2) }}°</p>
                <p>{{ $t('calc.topo.slope.ratio') }}: 1:{{ slope.result.ratio.toFixed(2) }}</p>
              </div>
            </div>
          </div>

          <!-- Volume Calculation -->
          <div class="grid-item">
            <div class="calculator-section">
              <h2>{{ $t('calc.topo.volume.title') }}</h2>
              <p>{{ $t('calc.topo.volume.description') }}</p>
              <div class="form-row">
                <div class="form-group">
                  <label>{{ $t('calc.topo.volume.area1') }} (m²):</label>
                  <input type="number" v-model.number="volume.area1" @input="computeVolume" />
                </div>
                <div class="form-group">
                  <label>{{ $t('calc.topo.volume.area2') }} (m²):</label>
                  <input type="number" v-model.number="volume.area2" @input="computeVolume" />
                </div>
              </div>
              <div class="form-group">
                <label>{{ $t('calc.topo.volume.distance') }} (m):</label>
                <input type="number" v-model.number="volume.distance" @input="computeVolume" />
              </div>
              <div class="results" v-if="volume.result.volume > 0">
                <p>{{ $t('calc.topo.volume.result') }}: {{ volume.result.volume.toFixed(2) }} m³</p>
              </div>
            </div>
          </div>
        </div>

        <!-- Hydraulics Tab -->
        <div v-show="activeTab === 'hydraulics'" class="grid-container">
          <!-- Manning's Equation -->
          <div class="grid-item">
            <div class="calculator-section">
              <h2>{{ $t('calc.hydraulics.manning.title') }}</h2>
              <p>{{ $t('calc.hydraulics.manning.description') }}</p>
              <div class="form-group">
                <label>{{ $t('calc.hydraulics.manning.flowRate') }} (m³/s):</label>
                <input type="number" v-model.number="hydraulics.flowRate" @input="computeHydraulics" />
              </div>
              <div class="form-group">
                <label>{{ $t('calc.hydraulics.manning.n') }}:</label>
                <input type="number" v-model.number="hydraulics.manningN" @input="computeHydraulics" step="0.001" />
              </div>
              <div class="form-group">
                <label>{{ $t('calc.hydraulics.manning.slope') }}:</label>
                <input type="number" v-model.number="hydraulics.slope" @input="computeHydraulics" step="0.0001" />
              </div>
              <div class="form-group">
                <label>{{ $t('calc.hydraulics.manning.baseWidth') }} (m):</label>
                <input type="number" v-model.number="hydraulics.baseWidth" @input="computeHydraulics" />
              </div>
              <div class="results">
                <p>{{ $t('calc.hydraulics.manning.flowDepth') }}: {{ hydraulics.result.flowDepth.toFixed(3) }} m</p>
              </div>
            </div>
          </div>

          <!-- Pipe Flow -->
          <div class="grid-item">
            <div class="calculator-section">
              <h2>{{ $t('calc.hydraulics.pipe.title') }}</h2>
              <p>{{ $t('calc.hydraulics.pipe.description') }}</p>
              <div class="form-group">
                <label>{{ $t('calc.hydraulics.pipe.diameter') }} (mm):</label>
                <input type="number" v-model.number="pipe.diameter" @input="computePipe" />
              </div>
              <div class="form-group">
                <label>{{ $t('calc.hydraulics.pipe.slope') }}:</label>
                <input type="number" v-model.number="pipe.slope" @input="computePipe" step="0.0001" />
              </div>
              <div class="form-group">
                <label>{{ $t('calc.hydraulics.pipe.n') }}:</label>
                <input type="number" v-model.number="pipe.n" @input="computePipe" step="0.001" />
              </div>
              <div class="results" v-if="pipe.result.capacity > 0">
                <p>{{ $t('calc.hydraulics.pipe.capacity') }}: {{ pipe.result.capacity.toFixed(3) }} m³/s</p>
                <p>{{ $t('calc.hydraulics.pipe.velocity') }}: {{ pipe.result.velocity.toFixed(2) }} m/s</p>
              </div>
            </div>
          </div>
        </div>

        <!-- Geometry Tab -->
        <div v-show="activeTab === 'geometry'" class="grid-container">
          <div class="grid-item">
            <div class="calculator-section">
              <h2>{{ $t('calc.geometry.title') }}</h2>
              <div class="form-group">
                <label>{{ $t('calc.geometry.shape') }}:</label>
                <select v-model="geometry.shape" @change="computeGeometry">
                  <option value="rectangle">{{ $t('calc.geometry.rectangle') }}</option>
                  <option value="circle">{{ $t('calc.geometry.circle') }}</option>
                  <option value="i-beam">{{ $t('calc.geometry.iBeam') }}</option>
                  <option value="triangle">{{ $t('calc.geometry.triangle') }}</option>
                </select>
              </div>
              
              <!-- Rectangle -->
              <div v-if="geometry.shape === 'rectangle'">
                <div class="form-row">
                  <div class="form-group">
                    <label>{{ $t('calc.geometry.width') }} (m):</label>
                    <input type="number" v-model.number="geometry.params.width" @input="computeGeometry" />
                  </div>
                  <div class="form-group">
                    <label>{{ $t('calc.geometry.height') }} (m):</label>
                    <input type="number" v-model.number="geometry.params.height" @input="computeGeometry" />
                  </div>
                </div>
              </div>
              
              <!-- Circle -->
              <div v-if="geometry.shape === 'circle'">
                <div class="form-group">
                  <label>{{ $t('calc.geometry.radius') }} (m):</label>
                  <input type="number" v-model.number="geometry.params.radius" @input="computeGeometry" />
                </div>
              </div>
              
              <!-- I-Beam -->
              <div v-if="geometry.shape === 'i-beam'">
                <div class="form-row">
                  <div class="form-group">
                    <label>{{ $t('calc.geometry.overallWidth') }} (m):</label>
                    <input type="number" v-model.number="geometry.params.w" @input="computeGeometry" />
                  </div>
                  <div class="form-group">
                    <label>{{ $t('calc.geometry.overallHeight') }} (m):</label>
                    <input type="number" v-model.number="geometry.params.h" @input="computeGeometry" />
                  </div>
                </div>
                <div class="form-row">
                  <div class="form-group">
                    <label>{{ $t('calc.geometry.flangeThickness') }} (m):</label>
                    <input type="number" v-model.number="geometry.params.tf" @input="computeGeometry" step="0.001" />
                  </div>
                  <div class="form-group">
                    <label>{{ $t('calc.geometry.webThickness') }} (m):</label>
                    <input type="number" v-model.number="geometry.params.tw" @input="computeGeometry" step="0.001" />
                  </div>
                </div>
              </div>
              
              <!-- Triangle -->
              <div v-if="geometry.shape === 'triangle'">
                <div class="form-row">
                  <div class="form-group">
                    <label>{{ $t('calc.geometry.base') }} (m):</label>
                    <input type="number" v-model.number="geometry.params.base" @input="computeGeometry" />
                  </div>
                  <div class="form-group">
                    <label>{{ $t('calc.geometry.triangleHeight') }} (m):</label>
                    <input type="number" v-model.number="geometry.params.tHeight" @input="computeGeometry" />
                  </div>
                </div>
              </div>
              
              <div class="results">
                <p>{{ $t('calc.geometry.area') }}: {{ geometry.result.area.toFixed(4) }} m²</p>
                <p>{{ $t('calc.geometry.ixx') }}: {{ geometry.result.ixx.toExponential(4) }} m⁴</p>
              </div>
            </div>
          </div>
        </div>

        <!-- Conversions Tab -->
        <div v-show="activeTab === 'conversions'" class="grid-container">
          <div class="grid-item">
            <div class="calculator-section">
              <h2>{{ $t('calc.conversions.title') }}</h2>
              <div class="form-group">
                <label>{{ $t('calc.conversions.value') }}:</label>
                <input type="number" v-model.number="conversion.value" @input="convertUnits" />
              </div>
              <div class="form-group">
                <label>{{ $t('calc.conversions.from') }}:</label>
                <select v-model="conversion.from" @change="convertUnits">
                  <optgroup :label="$t('calc.conversions.length')">
                    <option value="m">{{ $t('calc.conversions.meters') }} (m)</option>
                    <option value="ft">{{ $t('calc.conversions.feet') }} (ft)</option>
                    <option value="in">{{ $t('calc.conversions.inches') }} (in)</option>
                    <option value="cm">{{ $t('calc.conversions.centimeters') }} (cm)</option>
                    <option value="mm">{{ $t('calc.conversions.millimeters') }} (mm)</option>
                  </optgroup>
                  <optgroup :label="$t('calc.conversions.mass')">
                    <option value="kg">{{ $t('calc.conversions.kilograms') }} (kg)</option>
                    <option value="lb">{{ $t('calc.conversions.pounds') }} (lb)</option>
                    <option value="ton">{{ $t('calc.conversions.tonnes') }} (t)</option>
                  </optgroup>
                  <optgroup :label="$t('calc.conversions.pressure')">
                    <option value="Pa">{{ $t('calc.conversions.pascals') }} (Pa)</option>
                    <option value="kPa">{{ $t('calc.conversions.kilopascals') }} (kPa)</option>
                    <option value="psi">PSI</option>
                    <option value="bar">Bar</option>
                  </optgroup>
                </select>
              </div>
              <div class="form-group">
                <label>{{ $t('calc.conversions.to') }}:</label>
                <select v-model="conversion.to" @change="convertUnits">
                  <optgroup :label="$t('calc.conversions.length')">
                    <option value="m">{{ $t('calc.conversions.meters') }} (m)</option>
                    <option value="ft">{{ $t('calc.conversions.feet') }} (ft)</option>
                    <option value="in">{{ $t('calc.conversions.inches') }} (in)</option>
                    <option value="cm">{{ $t('calc.conversions.centimeters') }} (cm)</option>
                    <option value="mm">{{ $t('calc.conversions.millimeters') }} (mm)</option>
                  </optgroup>
                  <optgroup :label="$t('calc.conversions.mass')">
                    <option value="kg">{{ $t('calc.conversions.kilograms') }} (kg)</option>
                    <option value="lb">{{ $t('calc.conversions.pounds') }} (lb)</option>
                    <option value="ton">{{ $t('calc.conversions.tonnes') }} (t)</option>
                  </optgroup>
                  <optgroup :label="$t('calc.conversions.pressure')">
                    <option value="Pa">{{ $t('calc.conversions.pascals') }} (Pa)</option>
                    <option value="kPa">{{ $t('calc.conversions.kilopascals') }} (kPa)</option>
                    <option value="psi">PSI</option>
                    <option value="bar">Bar</option>
                  </optgroup>
                </select>
              </div>
              <div class="results">
                <p>{{ $t('calc.conversions.result') }}: {{ conversion.result.toFixed(4) }} {{ conversion.to }}</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue';
import { useI18n } from 'vue-i18n';
import { 
  PhBridge, 
  PhCalculator, 
  PhCube, 
  PhMountains, 
  PhDrop, 
  PhShapes, 
  PhArrowsLeftRight,
  PhWrench
} from '@phosphor-icons/vue';

const { t } = useI18n();

const activeTab = ref('structural');

const tabs = computed(() => [
  { id: 'structural', name: t('calc.tabs.structural'), icon: PhBridge },
  { id: 'estimates', name: t('calc.tabs.estimates'), icon: PhCalculator },
  { id: 'geotechnical', name: t('calc.tabs.geotechnical'), icon: PhCube },
  { id: 'topography', name: t('calc.tabs.topography'), icon: PhMountains },
  { id: 'hydraulics', name: t('calc.tabs.hydraulics'), icon: PhDrop },
  { id: 'geometry', name: t('calc.tabs.geometry'), icon: PhShapes },
  { id: 'conversions', name: t('calc.tabs.conversions'), icon: PhArrowsLeftRight }
]);

// Conversion
const conversion = reactive({
  value: 1,
  from: 'm',
  to: 'ft',
  result: 3.2808
});

// Geometry
const geometry = reactive({
  shape: 'rectangle',
  params: { width: 2, height: 3, radius: 1, w: 0.3, h: 0.5, tf: 0.05, tw: 0.03, base: 2, tHeight: 3 },
  result: { area: 6, ixx: 4.5 }
});

// Beam
const beam = reactive({
  span: 5, load: 10, ixx: 0.0004, E: 200,
  result: { bendingMoment: 0, deflection: 0 }
});

// Column
const column = reactive({
  length: 3, ixx_min: 0.0001, E: 200,
  result: { loadCapacity: 0 }
});

// Truss
const truss = reactive({
  span: 10, height: 2, load: 50,
  result: { rafterForce: 0, tieForce: 0 }
});

// Rebar
const rebarSlab = reactive({
  length: 10, width: 5, clearance: 75, diameter: 16, spacing: 200, layers: 1, stockLength: 12,
  result: { totalLength: 0, totalWeight: 0, numBars: 0 }
});

const rebarSingle = reactive({
  diameter: 12, length: 6,
  result: { weight: 0 }
});

// Brickwork
const brickwork = reactive({
  wallLength: 10, wallHeight: 2,
  result: { numBricks: 0, mortarVolume: 0 }
});

// Mix
const mix = reactive({
  requiredVolume: 1, ratio: { cement: 1, sand: 2, agg: 4 }, bulkFactor: 1.54,
  result: { cement: 0, sand: 0, aggregate: 0 }
});

// Hydraulics
const hydraulics = reactive({
  flowRate: 5, manningN: 0.013, slope: 0.001, baseWidth: 2,
  result: { flowDepth: 0 }
});

// Pipe
const pipe = reactive({
  diameter: 300, slope: 0.01, n: 0.013,
  result: { capacity: 0, velocity: 0 }
});

// Geotechnical
const geotech = reactive({
  cohesion: 10, phi: 30, gamma: 18, footingWidth: 1.5,
  result: { q_ult: 0 }
});

// Settlement
const settlement = reactive({
  load: 100, area: 2, depth: 2, E: 30000,
  result: { settlement: 0 }
});

// Earth Pressure
const earthPressure = reactive({
  gamma: 18, height: 3, phi: 30,
  result: { Ka: 0, Pa: 0 }
});

// Topography - Cross Section
const crossSection = reactive({
  method: 'average', left: 2, right: 3, length: 10,
  result: { area: 0, volume: 0 }
});

// Topography - Slope
const slope = reactive({
  rise: 2, run: 10,
  result: { percent: 0, degree: 0, ratio: 0 }
});

// Topography - Volume
const volume = reactive({
  area1: 100, area2: 150, distance: 20,
  result: { volume: 0 }
});

// Methods
const convertUnits = () => {
  const factors = {
    m: { ft: 3.28084, in: 39.3701, cm: 100, mm: 1000, m: 1 },
    ft: { m: 1/3.28084, in: 12, ft: 1 },
    in: { m: 1/39.3701, ft: 1/12, in: 1 },
    cm: { m: 0.01, cm: 1 },
    mm: { m: 0.001, mm: 1 },
    kg: { lb: 2.20462, ton: 0.001, kg: 1 },
    lb: { kg: 1/2.20462, lb: 1 },
    ton: { kg: 1000, ton: 1 },
    Pa: { kPa: 0.001, psi: 0.000145038, bar: 0.00001, Pa: 1 },
    kPa: { Pa: 1000, psi: 0.145038, bar: 0.01, kPa: 1 },
    psi: { Pa: 6894.76, kPa: 6.89476, psi: 1 },
    bar: { Pa: 100000, kPa: 100, bar: 1 }
  };
  const fromGroup = getUnitGroup(conversion.from);
  const toGroup = getUnitGroup(conversion.to);
  if (fromGroup === toGroup && factors[conversion.from] && factors[conversion.from][conversion.to]) {
    conversion.result = conversion.value * factors[conversion.from][conversion.to];
  } else {
    conversion.result = 0;
  }
};

const getUnitGroup = (unit) => {
  if (['m', 'ft', 'in', 'cm', 'mm'].includes(unit)) return 'length';
  if (['kg', 'lb', 'ton'].includes(unit)) return 'mass';
  if (['Pa', 'kPa', 'psi', 'bar'].includes(unit)) return 'pressure';
  return 'unknown';
};

const computeGeometry = () => {
  const p = geometry.params;
  switch (geometry.shape) {
    case 'rectangle':
      geometry.result.area = p.width * p.height;
      geometry.result.ixx = (p.width * Math.pow(p.height, 3)) / 12;
      break;
    case 'circle':
      geometry.result.area = Math.PI * Math.pow(p.radius, 2);
      geometry.result.ixx = (Math.PI * Math.pow(p.radius, 4)) / 4;
      break;
    case 'i-beam':
      const flangeArea = p.w * p.tf;
      const webArea = (p.h - 2 * p.tf) * p.tw;
      geometry.result.area = 2 * flangeArea + webArea;
      const ixx_total = (p.w * Math.pow(p.h, 3)) / 12;
      const ixx_void = ((p.w - p.tw) * Math.pow(p.h - 2 * p.tf, 3)) / 12;
      geometry.result.ixx = ixx_total - ixx_void;
      break;
    case 'triangle':
      geometry.result.area = 0.5 * p.base * p.tHeight;
      geometry.result.ixx = (p.base * Math.pow(p.tHeight, 3)) / 36;
      break;
  }
};

const computeBeam = () => {
  const { span, load, ixx, E } = beam;
  if (span > 0 && load > 0 && ixx > 0 && E > 0) {
    beam.result.bendingMoment = (load * span) / 4;
    beam.result.deflection = (load * 1000 * Math.pow(span, 3)) / (48 * (E * 1e9) * ixx);
  } else {
    beam.result.bendingMoment = 0;
    beam.result.deflection = 0;
  }
};

const computeColumn = () => {
  const { length, ixx_min, E } = column;
  if (length > 0 && ixx_min > 0 && E > 0) {
    column.result.loadCapacity = (Math.pow(Math.PI, 2) * (E * 1e9) * ixx_min) / Math.pow(length, 2) / 1000;
  } else {
    column.result.loadCapacity = 0;
  }
};

const computeRebarSlab = () => {
  const { length, width, diameter, spacing, layers, stockLength, clearance } = rebarSlab;
  if (length > 0 && width > 0 && diameter > 0 && spacing > 0 && layers > 0 && clearance >= 0) {
    const spacingM = spacing / 1000;
    const clearanceM = clearance / 1000;
    const steelDensity = 7850;

    if (length <= 2 * clearanceM || width <= 2 * clearanceM) {
      rebarSlab.result = { totalLength: 0, totalWeight: 0, numBars: 0 };
      return;
    }

    const numBarsAcrossWidth = Math.floor((width - 2 * clearanceM) / spacingM) + 1;
    const lenPerBarAlongLength = length - 2 * clearanceM;
    const numBarsAcrossLength = Math.floor((length - 2 * clearanceM) / spacingM) + 1;
    const lenPerBarAlongWidth = width - 2 * clearanceM;

    const totalLength = (numBarsAcrossWidth * lenPerBarAlongLength + numBarsAcrossLength * lenPerBarAlongWidth) * layers;
    rebarSlab.result.totalLength = totalLength;

    const radiusM = diameter / 2 / 1000;
    const totalVolume = Math.PI * Math.pow(radiusM, 2) * totalLength;
    rebarSlab.result.totalWeight = totalVolume * steelDensity;

    if (stockLength > 0) {
      rebarSlab.result.numBars = Math.ceil(totalLength / stockLength);
    } else {
      rebarSlab.result.numBars = 0;
    }
  } else {
    rebarSlab.result = { totalLength: 0, totalWeight: 0, numBars: 0 };
  }
};

const computeRebarSingle = () => {
  const { diameter, length } = rebarSingle;
  if (diameter > 0 && length > 0) {
    const radiusM = diameter / 2 / 1000;
    const volume = Math.PI * Math.pow(radiusM, 2) * length;
    rebarSingle.result.weight = volume * 7850;
  } else {
    rebarSingle.result.weight = 0;
  }
};

const computeTruss = () => {
  const { span, height, load } = truss;
  if (span > 0 && height > 0 && load > 0) {
    const rafterLength = Math.sqrt(Math.pow(height, 2) + Math.pow(span / 2, 2));
    const reaction = load / 2;
    truss.result.rafterForce = (reaction * rafterLength) / height;
    truss.result.tieForce = (truss.result.rafterForce * (span / 2)) / rafterLength;
  } else {
    truss.result = { rafterForce: 0, tieForce: 0 };
  }
};

const computeBrickwork = () => {
  const { wallLength, wallHeight } = brickwork;
  if (wallLength > 0 && wallHeight > 0) {
    const wallArea = wallLength * wallHeight;
    const brickAreaWithMortar = 0.215 * 0.065 + 0.01;
    brickwork.result.numBricks = Math.ceil(wallArea / brickAreaWithMortar);
    const totalBrickArea = brickwork.result.numBricks * 0.215 * 0.065;
    brickwork.result.mortarVolume = (wallArea - totalBrickArea) * 0.1025;
  } else {
    brickwork.result = { numBricks: 0, mortarVolume: 0 };
  }
};

const computeMix = () => {
  const { requiredVolume, ratio, bulkFactor } = mix;
  if (requiredVolume > 0) {
    const totalRatio = ratio.cement + ratio.sand + ratio.agg;
    const dryVolume = requiredVolume * bulkFactor;
    mix.result.cement = (dryVolume * ratio.cement) / totalRatio;
    mix.result.sand = (dryVolume * ratio.sand) / totalRatio;
    mix.result.aggregate = (dryVolume * ratio.agg) / totalRatio;
  } else {
    mix.result = { cement: 0, sand: 0, aggregate: 0 };
  }
};

const computeHydraulics = () => {
  const { flowRate, manningN, slope, baseWidth } = hydraulics;
  if (flowRate > 0 && manningN > 0 && slope > 0 && baseWidth > 0) {
    let y = Math.pow((flowRate * manningN) / (baseWidth * Math.sqrt(slope)), 3/5);
    hydraulics.result.flowDepth = y;
  } else {
    hydraulics.result.flowDepth = 0;
  }
};

const computePipe = () => {
  const { diameter, slope, n } = pipe;
  if (diameter > 0 && slope > 0 && n > 0) {
    const D = diameter / 1000;
    const A = Math.PI * Math.pow(D/2, 2);
    const P = Math.PI * D;
    const R = A / P;
    const Q = (1/n) * A * Math.pow(R, 2/3) * Math.pow(slope, 0.5);
    pipe.result.capacity = Q;
    pipe.result.velocity = Q / A;
  } else {
    pipe.result = { capacity: 0, velocity: 0 };
  }
};

const computeBearingCapacity = () => {
  const { cohesion, phi, gamma, footingWidth } = geotech;
  if (phi >= 0 && gamma > 0 && footingWidth > 0) {
    const phiRad = phi * (Math.PI / 180);
    const Nq = Math.pow(Math.tan(Math.PI/4 + phiRad/2), 2) * Math.exp(Math.PI * Math.tan(phiRad));
    const Nc = (Nq - 1) / Math.tan(phiRad);
    const Ny = 2 * (Nq + 1) * Math.tan(phiRad);
    geotech.result.q_ult = (cohesion * Nc) + (0.5 * gamma * footingWidth * Ny);
  } else {
    geotech.result.q_ult = 0;
  }
};

const computeSettlement = () => {
  const { load, area, depth, E } = settlement;
  if (load > 0 && area > 0 && depth > 0 && E > 0) {
    const stress = load / area;
    settlement.result.settlement = (stress * depth) / E;
  } else {
    settlement.result.settlement = 0;
  }
};

const computeEarthPressure = () => {
  const { gamma, height, phi } = earthPressure;
  if (gamma > 0 && height > 0 && phi > 0) {
    const phiRad = phi * (Math.PI / 180);
    earthPressure.result.Ka = Math.pow(Math.tan(Math.PI/4 - phiRad/2), 2);
    earthPressure.result.Pa = 0.5 * gamma * Math.pow(height, 2) * earthPressure.result.Ka;
  } else {
    earthPressure.result = { Ka: 0, Pa: 0 };
  }
};

const computeCrossSection = () => {
  const { method, left, right, length } = crossSection;
  if (method === 'average') {
    const avgDepth = (left + right) / 2;
    crossSection.result.area = avgDepth * 1; // per meter width
    crossSection.result.volume = crossSection.result.area * length;
  }
};

const computeSlope = () => {
  const { rise, run } = slope;
  if (rise > 0 && run > 0) {
    slope.result.percent = (rise / run) * 100;
    slope.result.degree = Math.atan(rise / run) * (180 / Math.PI);
    slope.result.ratio = run / rise;
  } else {
    slope.result = { percent: 0, degree: 0, ratio: 0 };
  }
};

const computeVolume = () => {
  const { area1, area2, distance } = volume;
  if (area1 >= 0 && area2 >= 0 && distance > 0) {
    volume.result.volume = ((area1 + area2) / 2) * distance;
  } else {
    volume.result.volume = 0;
  }
};

// Initialize calculations on mount
onMounted(() => {
  convertUnits();
  computeGeometry();
  computeBeam();
  computeColumn();
  computeRebarSlab();
  computeRebarSingle();
  computeTruss();
  computeBrickwork();
  computeMix();
  computeHydraulics();
  computePipe();
  computeBearingCapacity();
  computeSettlement();
  computeEarthPressure();
  computeCrossSection();
  computeSlope();
  computeVolume();
});
</script>

<style scoped>
.engineering-calculator {
  min-height: 100vh;
  background: var(--page-bg);
  padding: calc(var(--header-offset) + var(--space-2xl)) 0 var(--space-4xl);
}

.page-header {
  text-align: center;
  margin-bottom: var(--space-2xl);
}

.page-title {
  font-family: var(--font-heading);
  font-size: var(--text-4xl);
  font-weight: 700;
  color: var(--secondary);
  margin-bottom: var(--space-sm);
}

.page-subtitle {
  font-family: var(--font-body);
  font-size: var(--text-lg);
  color: var(--text-muted);
}

.calculator-tabs {
  display: flex;
  justify-content: center;
  gap: var(--space-sm);
  margin-bottom: var(--space-xl);
  flex-wrap: wrap;
}

.tab-button {
  display: flex;
  align-items: center;
  gap: var(--space-xs);
  padding: var(--space-sm) var(--space-lg);
  background: var(--bg);
  border: 2px solid var(--gray-200);
  border-radius: var(--radius-lg);
  font-family: var(--font-heading);
  font-size: var(--text-sm);
  font-weight: 600;
  color: var(--text-muted);
  cursor: pointer;
  transition: all var(--transition-base);
}

.tab-button:hover {
  border-color: var(--primary-light);
  color: var(--primary);
}

.tab-button.active {
  background: var(--primary);
  border-color: var(--primary);
  color: var(--bg);
}

.tab-content {
  padding-top: var(--space-md);
}

.grid-container {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
  gap: var(--space-lg);
}

.grid-item {
  background: var(--bg);
  border: 1px solid var(--gray-200);
  border-radius: var(--radius-xl);
  padding: var(--space-lg);
  box-shadow: var(--shadow-sm);
}

.grid-item.large-item {
  grid-column: 1 / -1;
}

.calculator-section h2 {
  font-family: var(--font-heading);
  font-size: var(--text-xl);
  color: var(--secondary);
  border-bottom: 2px solid var(--secondary);
  padding-bottom: var(--space-xs);
  margin-bottom: var(--space-md);
}

.calculator-section h3 {
  font-family: var(--font-heading);
  font-size: var(--text-lg);
  color: var(--primary);
  margin-top: var(--space-lg);
  margin-bottom: var(--space-sm);
}

.calculator-section p {
  font-family: var(--font-body);
  font-size: var(--text-sm);
  color: var(--text-muted);
  margin-bottom: var(--space-md);
}

.form-group {
  margin-bottom: var(--space-md);
}

.form-group label {
  display: block;
  font-family: var(--font-heading);
  font-size: var(--text-sm);
  font-weight: 600;
  color: var(--text);
  margin-bottom: var(--space-xs);
}

.form-row {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: var(--space-md);
}

input[type="number"],
select {
  width: 100%;
  padding: var(--space-sm) var(--space-md);
  font-family: var(--font-body);
  font-size: var(--text-base);
  color: var(--text);
  background: var(--gray-50);
  border: 2px solid var(--gray-200);
  border-radius: var(--radius-md);
  transition: all var(--transition-fast);
}

input:focus, select:focus {
  outline: none;
  border-color: var(--primary);
  background: var(--bg);
}

.results {
  background: var(--gray-100);
  border: 1px solid var(--gray-200);
  padding: var(--space-md);
  border-radius: var(--radius-md);
  margin-top: var(--space-md);
}

.results p {
  margin: var(--space-xs) 0;
  font-family: var(--font-heading);
  font-weight: 600;
  color: var(--secondary);
  border: none;
  padding: 0;
}

.mt-4 {
  margin-top: var(--space-xl);
}

.ratio-inputs {
  display: flex;
  align-items: center;
  gap: var(--space-xs);
}

.ratio-inputs input {
  flex: 1;
}

.ratio-inputs span {
  font-weight: bold;
  color: var(--text-muted);
}

@media (max-width: 768px) {
  .page-title {
    font-size: var(--text-3xl);
  }
  
  .form-row {
    grid-template-columns: 1fr;
  }
  
  .grid-container {
    grid-template-columns: 1fr;
  }
  
  .tab-button {
    padding: var(--space-xs) var(--space-md);
    font-size: var(--text-xs);
  }
}
</style>
