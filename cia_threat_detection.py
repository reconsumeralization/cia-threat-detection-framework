#!/usr/bin/env python3
"""
CIA-Inspired Threat Detection & Response System

Based on Andrew Bustamante's CIA training methodology:
- Four sympathetic responses (Fight, Flight, Freeze, Fawn)
- Brain hemisphere processing (emotional vs logical)
- Box breathing stress management
- Absolutism decision framework
- Surveillance detection protocols
- Tracking vs Targeting classification

Author: Security Research Team
Date: October 25, 2025
"""

import time
import logging
from datetime import datetime, timedelta
from enum import Enum
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Tuple
import json
import random
from collections import defaultdict


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class SympatheticResponse(Enum):
    """
    The four sympathetic responses to threats.

    CIA Teaching: 3 of 4 will get you killed in hostile territory.
    Only FAWN disarms the opponent.
    """
    FIGHT = "fight"      # [!] Confrontation - DEADLY
    FLIGHT = "flight"    # [!] Running away - DEADLY
    FREEZE = "freeze"    # [!] No action - DEADLY
    FAWN = "fawn"        # [+] Appeasement - SURVIVAL


class BrainHemisphere(Enum):
    """
    Two-hemisphere brain processing system.

    Right brain: FAST emotional processing
    Left brain: SLOW logical processing
    """
    RIGHT_EMOTIONAL = "right_emotional"  # Fast, triggers fear
    LEFT_LOGICAL = "left_logical"        # Slow, calms down


class ThreatLevel(Enum):
    """Threat classification levels"""
    BENIGN = "benign"           # No threat
    TRACKING = "tracking"        # Passive data collection
    SUSPICIOUS = "suspicious"    # Potential threat
    TARGETING = "targeting"      # Active investigation
    HOSTILE = "hostile"          # Imminent danger


@dataclass
class ThreatEvent:
    """Represents a detected threat event"""
    timestamp: datetime
    event_type: str
    severity: ThreatLevel
    source_ip: Optional[str] = None
    source_location: Optional[str] = None
    indicators: List[str] = field(default_factory=list)
    confidence: float = 0.0
    metadata: Dict = field(default_factory=dict)


@dataclass
class SurveillanceIndicator:
    """Indicators of surveillance activity"""
    timestamp: datetime
    indicator_type: str
    location: str
    repetition_count: int = 1
    confidence_score: float = 0.0


class BoxBreathing:
    """
    CIA box breathing technique for stress management.

    Pattern: 4-4-4-4 (Inhale-Hold-Exhale-Hold)

    Purpose:
    - Lower heart rate
    - Reduce blood pressure
    - Calm central nervous system
    - Bring logical brain online
    """

    def __init__(self, count: int = 4):
        self.count = count
        self.cycle_duration = count * 4  # Total seconds per cycle

    def execute_cycle(self, cycles: int = 1) -> Dict[str, any]:
        """
        Execute breathing cycles.

        Returns stress reduction metrics.
        """
        logger.info(f"[*] Starting box breathing: {cycles} cycle(s)")

        initial_stress = self._measure_stress_level()

        for cycle in range(cycles):
            logger.info(f"Cycle {cycle + 1}/{cycles}:")

            # Inhale
            logger.info(f"  -> Inhale ({self.count} counts)")
            time.sleep(self.count * 0.1)  # Simulated timing

            # Hold
            logger.info(f"  -> Hold ({self.count} counts)")
            time.sleep(self.count * 0.1)

            # Exhale
            logger.info(f"  -> Exhale ({self.count} counts)")
            time.sleep(self.count * 0.1)

            # Hold
            logger.info(f"  -> Hold ({self.count} counts)")
            time.sleep(self.count * 0.1)

        final_stress = self._measure_stress_level()
        reduction = initial_stress - final_stress

        return {
            'cycles_completed': cycles,
            'initial_stress': initial_stress,
            'final_stress': final_stress,
            'reduction': reduction,
            'reduction_percent': (reduction / initial_stress * 100) if initial_stress > 0 else 0
        }

    def _measure_stress_level(self) -> float:
        """
        Simulate stress level measurement.
        In production: would integrate with biometric sensors.
        """
        # Simulated stress level (0-100)
        return random.uniform(30, 90)


class AbsolutismEngine:
    """
    Mental exercise of absolutism for decision-making under stress.

    CIA Teaching: Reduce infinite "what ifs" to just 2 outcomes.
    - What if I succeed?
    - What if I fail?
    Everything else is artificial stress.
    """

    @staticmethod
    def analyze_situation(situation: str, options: List[str]) -> Dict[str, any]:
        """
        Apply absolutism to reduce decision complexity.

        Args:
            situation: Description of the situation
            options: List of possible actions

        Returns:
            Simplified binary decision framework
        """
        logger.info(f"[*] Applying absolutism to: {situation}")

        # Before: Complex decision tree with many "what ifs"
        artificial_stressors = [
            "What if they have drones?",
            "What if they're at my hotel?",
            "What if there's a van?",
            "What if they tracked my phone?",
            "What if...?",
            "What if...?",
        ]

        logger.info("[!] Eliminating artificial stress:")
        for stressor in artificial_stressors:
            logger.info(f"   {stressor} -> ARTIFICIAL")

        # After: Binary outcome
        binary_outcomes = {
            'success': f"Situation resolves successfully",
            'failure': f"Situation does not resolve",
            'artificial_stress_eliminated': len(artificial_stressors),
            'mental_clarity': "ACHIEVED",
            'action_required': options[0] if options else "Continue current plan"
        }

        logger.info("[+] Absolutism applied:")
        logger.info(f"   Outcome 1: SUCCESS")
        logger.info(f"   Outcome 2: FAILURE")
        logger.info(f"   Decision: {binary_outcomes['action_required']}")

        return binary_outcomes


class SurveillanceDetector:
    """
    CIA surveillance detection system.

    Detects when system is under active observation/targeting.

    Emotional Rollercoaster:
    1. JOY (5 sec): "I detected them!"
    2. PANIC (10 sec): "They have every advantage!"
    3. RESPONSE: Box breathing -> Absolutism -> Execute
    """

    def __init__(self):
        self.surveillance_indicators: List[SurveillanceIndicator] = []
        self.detection_threshold = 3  # Minimum indicators for confirmation
        self.box_breathing = BoxBreathing()
        self.absolutism = AbsolutismEngine()

    def detect_surveillance(self, events: List[ThreatEvent]) -> Tuple[bool, Dict]:
        """
        Analyze events for surveillance patterns.

        Returns:
            (is_under_surveillance, response_protocol)
        """
        logger.info("[*] Running surveillance detection analysis...")

        # Pattern detection
        patterns = self._analyze_patterns(events)

        # Check for surveillance indicators
        repetitive_access = patterns['repetitive_access_count'] >= 3
        time_correlation = patterns['time_correlation'] > 0.7
        multi_vector = patterns['unique_vectors'] >= 2

        surveillance_score = (
            (repetitive_access * 0.4) +
            (time_correlation * 0.3) +
            (multi_vector * 0.3)
        )

        under_surveillance = surveillance_score > 0.6

        if under_surveillance:
            logger.warning("[!] SURVEILLANCE DETECTED!")
            response = self._execute_surveillance_response(patterns)
        else:
            logger.info("[+] No surveillance detected")
            response = {'status': 'clear', 'surveillance_score': surveillance_score}

        return under_surveillance, response

    def _analyze_patterns(self, events: List[ThreatEvent]) -> Dict:
        """Analyze events for surveillance patterns"""

        # Group by source
        source_counts = defaultdict(int)
        time_windows = defaultdict(list)
        unique_vectors = set()

        for event in events:
            if event.source_ip:
                source_counts[event.source_ip] += 1
                time_windows[event.source_ip].append(event.timestamp)
                unique_vectors.add(event.event_type)

        # Calculate time correlation
        max_time_correlation = 0.0
        for source, timestamps in time_windows.items():
            if len(timestamps) >= 2:
                # Check for regular intervals (indicates systematic monitoring)
                intervals = [
                    (timestamps[i+1] - timestamps[i]).total_seconds()
                    for i in range(len(timestamps)-1)
                ]
                if intervals:
                    avg_interval = sum(intervals) / len(intervals)
                    variance = sum((i - avg_interval)**2 for i in intervals) / len(intervals)
                    # Low variance = regular intervals = high correlation
                    correlation = 1.0 / (1.0 + variance / 1000)
                    max_time_correlation = max(max_time_correlation, correlation)

        return {
            'repetitive_access_count': max(source_counts.values()) if source_counts else 0,
            'time_correlation': max_time_correlation,
            'unique_vectors': len(unique_vectors),
            'total_events': len(events),
            'unique_sources': len(source_counts)
        }

    def _execute_surveillance_response(self, patterns: Dict) -> Dict:
        """
        Execute CIA surveillance response protocol.

        1. JOY: Recognition
        2. PANIC: Realization
        3. RESPONSE: Control & Execute
        """
        response = {
            'detection_time': datetime.now(),
            'patterns': patterns,
            'protocol_stages': []
        }

        # Stage 1: JOY (5 seconds)
        logger.info("[+] Stage 1: RECOGNITION (5 sec)")
        logger.info("   -> 'I can see my surveillance team!'")
        logger.info("   -> 'It worked! My training worked!'")
        logger.info("   -> *Internal high five*")
        response['protocol_stages'].append({
            'stage': 'joy',
            'duration': 5,
            'status': 'completed'
        })
        time.sleep(0.5)  # Simulated

        # Stage 2: PANIC (10 seconds)
        logger.warning("[!] Stage 2: PANIC (10 sec)")
        logger.warning("   -> 'They have EVERY advantage over me'")
        logger.warning("   -> 'I don't know how many there are'")
        logger.warning("   -> 'Are there drones? Phone tracking?'")
        response['protocol_stages'].append({
            'stage': 'panic',
            'duration': 10,
            'physical_signs': ['increased_heart_rate', 'sweating', 'hyperalert']
        })
        time.sleep(0.5)

        # Stage 3: RESPONSE - Box Breathing
        logger.info("[*] Stage 3a: CONTROL - Box Breathing")
        breathing_results = self.box_breathing.execute_cycle(cycles=2)
        response['box_breathing'] = breathing_results

        # Stage 3b: RESPONSE - Absolutism
        logger.info("[*] Stage 3b: CONTROL - Absolutism")
        absolutism_results = self.absolutism.analyze_situation(
            situation="Under surveillance in hostile environment",
            options=["Execute surveillance detection route as trained"]
        )
        response['absolutism'] = absolutism_results

        # Stage 3c: Execute
        logger.info("▶️ Stage 3c: EXECUTE")
        logger.info("   -> Continue fawning behavior")
        logger.info("   -> Execute surveillance detection route")
        logger.info("   -> 'At this exact moment, I'm not currently being arrested'")
        response['protocol_stages'].append({
            'stage': 'execute',
            'action': 'surveillance_detection_route',
            'status': 'in_progress'
        })

        return response


class ThreatResponseClassifier:
    """
    Classifies appropriate response based on CIA sympathetic response framework.

    Goal: Always choose FAWN over FIGHT/FLIGHT/FREEZE
    """

    @staticmethod
    def classify_response(
        threat: ThreatEvent,
        available_responses: List[SympatheticResponse]
    ) -> Tuple[SympatheticResponse, str]:
        """
        Determine optimal response to threat.

        CIA Rule: FAWN is almost always correct in hostile territory.
        """
        # Priority order (CIA training)
        priority = [
            SympatheticResponse.FAWN,    # 1st choice - disarms
            SympatheticResponse.FREEZE,  # 2nd choice - buy time
            SympatheticResponse.FLIGHT,  # 3rd choice - escape
            SympatheticResponse.FIGHT    # Last resort - high risk
        ]

        for response in priority:
            if response in available_responses:
                reason = ThreatResponseClassifier._get_response_reason(
                    response, threat
                )
                return response, reason

        # Default to FAWN
        return SympatheticResponse.FAWN, "Default to appeasement strategy"

    @staticmethod
    def _get_response_reason(
        response: SympatheticResponse,
        threat: ThreatEvent
    ) -> str:
        """Get reasoning for response choice"""
        reasons = {
            SympatheticResponse.FAWN: (
                f"Appeasement strategy for {threat.severity.value} threat. "
                "Disarms opponent, builds trust, buys time for intelligence gathering."
            ),
            SympatheticResponse.FREEZE: (
                f"Freeze response to assess {threat.severity.value} threat. "
                "Buying time for analysis without escalation."
            ),
            SympatheticResponse.FLIGHT: (
                f"Tactical retreat from {threat.severity.value} threat. "
                "Escape to regroup and gather reinforcements."
            ),
            SympatheticResponse.FIGHT: (
                f"Direct confrontation with {threat.severity.value} threat. "
                "[!] HIGH RISK - Only when no other options available."
            )
        }
        return reasons.get(response, "Unknown response reasoning")


class TrackingVsTargetingClassifier:
    """
    Distinguish between passive tracking and active targeting.

    TRACKING: Everyone, automated, cheap, at scale
    TARGETING: Very few, manual, expensive, dedicated resources

    CIA Truth: "Once you are targeted, you can't hide."
    """

    def __init__(self):
        self.tracking_indicators = [
            'automated_scan',
            'port_scan',
            'banner_grab',
            'web_crawl',
            'routine_monitoring'
        ]

        self.targeting_indicators = [
            'customized_exploit',
            'spear_phishing',
            'persistent_reconnection',
            'credential_stuffing',
            'time_correlation',
            'multi_vector_attack',
            'zero_day_exploit'
        ]

    def classify(self, events: List[ThreatEvent]) -> Dict[str, any]:
        """
        Classify threat activity as tracking vs targeting.

        Returns:
            Classification with confidence and recommendations
        """
        tracking_score = 0
        targeting_score = 0

        for event in events:
            # Check indicators
            for indicator in event.indicators:
                if any(t in indicator.lower() for t in self.tracking_indicators):
                    tracking_score += 1
                if any(t in indicator.lower() for t in self.targeting_indicators):
                    targeting_score += 2  # Weighted higher

        # Calculate percentages
        total = tracking_score + targeting_score
        if total == 0:
            return {
                'classification': 'UNKNOWN',
                'confidence': 0.0,
                'recommendation': 'Insufficient data'
            }

        tracking_pct = tracking_score / total
        targeting_pct = targeting_score / total

        # Determine classification
        if targeting_pct > 0.6:
            classification = ThreatLevel.TARGETING
            confidence = targeting_pct
            recommendation = (
                "[!] ACTIVE TARGETING DETECTED\n"
                "CIA Warning: 'Once targeted, you cannot hide.'\n"
                "Actions:\n"
                "  1. Assume full compromise\n"
                "  2. Activate incident response team\n"
                "  3. Preserve evidence\n"
                "  4. Consider they have:\n"
                "     - More resources than you\n"
                "     - More time than you\n"
                "     - Stronger dedication than you\n"
                "  5. DO NOT attempt to hide - focus on response"
            )
        elif tracking_pct > 0.6:
            classification = ThreatLevel.TRACKING
            confidence = tracking_pct
            recommendation = (
                "ℹ️ PASSIVE TRACKING DETECTED\n"
                "Normal internet activity - automated scanners.\n"
                "Actions:\n"
                "  1. Standard security hygiene\n"
                "  2. Monitor for escalation to targeting\n"
                "  3. No immediate threat\n"
                "  4. You get convenience/security from tracking"
            )
        else:
            classification = ThreatLevel.SUSPICIOUS
            confidence = 0.5
            recommendation = (
                "[!] SUSPICIOUS ACTIVITY\n"
                "Mixed indicators - needs investigation.\n"
                "Actions:\n"
                "  1. Enhanced monitoring\n"
                "  2. Look for patterns\n"
                "  3. Prepare for potential targeting"
            )

        return {
            'classification': classification.value,
            'confidence': confidence,
            'tracking_score': tracking_score,
            'targeting_score': targeting_score,
            'tracking_pct': tracking_pct,
            'targeting_pct': targeting_pct,
            'recommendation': recommendation,
            'event_count': len(events)
        }


class StressInoculationTrainer:
    """
    Training system for stress inoculation.

    CIA Principle: Repeated exposure to fear builds immunity.

    Like vaccine:
    - Flu vaccine -> Inoculation against flu
    - COVID vaccine -> Inoculation against COVID
    - Fear exposure -> Inoculation against fear
    """

    def __init__(self):
        self.training_scenarios = [
            {
                'name': 'Port Scan Detection',
                'difficulty': 1,
                'description': 'Detect and respond to port scanning activity'
            },
            {
                'name': 'Brute Force Attack',
                'difficulty': 2,
                'description': 'Handle authentication brute force attempts'
            },
            {
                'name': 'DDoS Mitigation',
                'difficulty': 3,
                'description': 'Mitigate distributed denial of service attack'
            },
            {
                'name': 'APT Detection',
                'difficulty': 4,
                'description': 'Identify advanced persistent threat indicators'
            },
            {
                'name': 'Active Breach Response',
                'difficulty': 5,
                'description': 'Respond to confirmed system compromise'
            }
        ]
        self.training_history = []

    def run_scenario(self, scenario_index: int) -> Dict[str, any]:
        """
        Run a stress inoculation training scenario.

        Simulates high-stress security incident for practice.
        """
        if scenario_index >= len(self.training_scenarios):
            return {'error': 'Invalid scenario index'}

        scenario = self.training_scenarios[scenario_index]

        logger.info(f"[*] Training Scenario: {scenario['name']}")
        logger.info(f"   Difficulty: {scenario['difficulty']}/5")
        logger.info(f"   {scenario['description']}")

        # Simulate stress response
        initial_stress = random.uniform(50, 95)
        logger.info(f"   Initial stress level: {initial_stress:.1f}/100")

        # Apply box breathing
        logger.info("   Applying box breathing...")
        box_breathing = BoxBreathing()
        breathing_result = box_breathing.execute_cycle(cycles=2)

        # Calculate training outcome
        stress_reduction = breathing_result['reduction']
        final_stress = initial_stress - stress_reduction

        # Determine performance
        if final_stress < 30:
            performance = "EXCELLENT"
        elif final_stress < 50:
            performance = "GOOD"
        elif final_stress < 70:
            performance = "ACCEPTABLE"
        else:
            performance = "NEEDS_IMPROVEMENT"

        result = {
            'scenario': scenario['name'],
            'difficulty': scenario['difficulty'],
            'initial_stress': initial_stress,
            'final_stress': final_stress,
            'stress_reduction': stress_reduction,
            'performance': performance,
            'timestamp': datetime.now()
        }

        self.training_history.append(result)

        logger.info(f"   Final stress level: {final_stress:.1f}/100")
        logger.info(f"   Performance: {performance}")

        return result

    def get_training_progress(self) -> Dict[str, any]:
        """Get training progress statistics"""
        if not self.training_history:
            return {'message': 'No training completed yet'}

        avg_initial = sum(r['initial_stress'] for r in self.training_history) / len(self.training_history)
        avg_final = sum(r['final_stress'] for r in self.training_history) / len(self.training_history)
        avg_reduction = sum(r['stress_reduction'] for r in self.training_history) / len(self.training_history)

        performance_counts = defaultdict(int)
        for result in self.training_history:
            performance_counts[result['performance']] += 1

        return {
            'total_scenarios': len(self.training_history),
            'avg_initial_stress': avg_initial,
            'avg_final_stress': avg_final,
            'avg_stress_reduction': avg_reduction,
            'performance_breakdown': dict(performance_counts),
            'improvement_trend': avg_initial - avg_final
        }


class CIAThreatDetectionSystem:
    """
    Main CIA-inspired threat detection and response system.

    Integrates:
    - Sympathetic response framework
    - Box breathing stress management
    - Absolutism decision engine
    - Surveillance detection
    - Tracking vs targeting classification
    - Stress inoculation training
    """

    def __init__(self):
        self.surveillance_detector = SurveillanceDetector()
        self.response_classifier = ThreatResponseClassifier()
        self.tracking_classifier = TrackingVsTargetingClassifier()
        self.trainer = StressInoculationTrainer()
        self.threat_log: List[ThreatEvent] = []

        logger.info("[+] CIA Threat Detection System initialized")

    def analyze_threat(self, event: ThreatEvent) -> Dict[str, any]:
        """
        Comprehensive threat analysis using CIA methodology.
        """
        logger.info(f"\n{'='*70}")
        logger.info(f"[*] THREAT ANALYSIS: {event.event_type}")
        logger.info(f"{'='*70}")

        # Log event
        self.threat_log.append(event)

        # 1. Classify tracking vs targeting
        tracking_analysis = self.tracking_classifier.classify([event])

        # 2. Determine sympathetic response
        available_responses = list(SympatheticResponse)
        response_type, response_reason = self.response_classifier.classify_response(
            event,
            available_responses
        )

        # 3. Check for surveillance patterns (if multiple events)
        surveillance_detected = False
        surveillance_response = {}
        if len(self.threat_log) >= 3:
            surveillance_detected, surveillance_response = \
                self.surveillance_detector.detect_surveillance(self.threat_log[-10:])

        # 4. Apply absolutism for decision clarity
        absolutism = AbsolutismEngine()
        decision_framework = absolutism.analyze_situation(
            situation=f"{event.event_type} - {event.severity.value}",
            options=[response_type.value]
        )

        # Compile analysis
        analysis = {
            'event': {
                'type': event.event_type,
                'severity': event.severity.value,
                'timestamp': event.timestamp.isoformat(),
                'source': event.source_ip or 'unknown',
                'confidence': event.confidence
            },
            'tracking_vs_targeting': tracking_analysis,
            'recommended_response': {
                'type': response_type.value,
                'reason': response_reason,
                'cia_principle': self._get_response_principle(response_type)
            },
            'surveillance_detected': surveillance_detected,
            'surveillance_response': surveillance_response,
            'decision_framework': decision_framework,
            'total_events_analyzed': len(self.threat_log)
        }

        # Display results
        self._display_analysis(analysis)

        return analysis

    def _get_response_principle(self, response: SympatheticResponse) -> str:
        """Get CIA principle for response type"""
        principles = {
            SympatheticResponse.FAWN: (
                "FAWN response disarms opponent. "
                "3 of 4 responses will get you killed - FAWN is survival."
            ),
            SympatheticResponse.FREEZE: (
                "FREEZE to assess. High risk in hostile territory."
            ),
            SympatheticResponse.FLIGHT: (
                "FLIGHT is tactical retreat. High risk in hostile territory."
            ),
            SympatheticResponse.FIGHT: (
                "[!] FIGHT is direct confrontation. "
                "Almost certainly deadly in hostile territory."
            )
        }
        return principles.get(response, "Unknown principle")

    def _display_analysis(self, analysis: Dict):
        """Display formatted analysis results"""
        logger.info("\n[*] ANALYSIS RESULTS:")
        logger.info(f"   Event: {analysis['event']['type']}")
        logger.info(f"   Severity: {analysis['event']['severity']}")
        logger.info(f"   Classification: {analysis['tracking_vs_targeting']['classification']}")
        logger.info(f"   Confidence: {analysis['tracking_vs_targeting']['confidence']:.1%}")
        logger.info(f"\n   Recommended Response: {analysis['recommended_response']['type'].upper()}")
        logger.info(f"   Reason: {analysis['recommended_response']['reason']}")
        logger.info(f"\n   Surveillance Detected: {'YES [!]' if analysis['surveillance_detected'] else 'NO [+]'}")
        logger.info(f"{'='*70}\n")

    def run_training_session(self):
        """Run complete stress inoculation training session"""
        logger.info("\n[*] STRESS INOCULATION TRAINING SESSION")
        logger.info("="*70)
        logger.info("CIA Principle: Repeated exposure to fear builds immunity\n")

        # Run all scenarios in order
        for i, scenario in enumerate(self.trainer.training_scenarios):
            logger.info(f"\nScenario {i+1}/{len(self.trainer.training_scenarios)}")
            result = self.trainer.run_scenario(i)
            time.sleep(0.5)  # Brief pause between scenarios

        # Show progress
        progress = self.trainer.get_training_progress()
        logger.info("\n📈 TRAINING PROGRESS SUMMARY:")
        logger.info(f"   Total scenarios completed: {progress['total_scenarios']}")
        logger.info(f"   Average stress reduction: {progress['avg_stress_reduction']:.1f} points")
        logger.info(f"   Overall improvement: {progress['improvement_trend']:.1f} points")
        logger.info(f"   Performance breakdown: {progress['performance_breakdown']}")
        logger.info("="*70 + "\n")


def demo_cia_system():
    """Demonstrate the CIA threat detection system"""

    print("\n" + "="*70)
    print("  CIA-INSPIRED THREAT DETECTION & RESPONSE SYSTEM")
    print("  Based on Andrew Bustamante's Training Methodology")
    print("="*70 + "\n")

    # Initialize system
    system = CIAThreatDetectionSystem()

    # Demo 1: Tracking vs Targeting
    print("\n[*] DEMO 1: Passive Tracking Detection")
    print("-" * 70)

    tracking_event = ThreatEvent(
        timestamp=datetime.now(),
        event_type="Port Scan",
        severity=ThreatLevel.TRACKING,
        source_ip="192.168.1.100",
        indicators=['automated_scan', 'port_scan'],
        confidence=0.8
    )
    system.analyze_threat(tracking_event)

    time.sleep(1)

    # Demo 2: Active Targeting
    print("\n[*] DEMO 2: Active Targeting Detection")
    print("-" * 70)

    targeting_event = ThreatEvent(
        timestamp=datetime.now(),
        event_type="Spear Phishing",
        severity=ThreatLevel.TARGETING,
        source_ip="203.0.113.42",
        indicators=['customized_exploit', 'spear_phishing', 'persistent_reconnection'],
        confidence=0.95
    )
    system.analyze_threat(targeting_event)

    time.sleep(1)

    # Demo 3: Surveillance Detection
    print("\n[*] DEMO 3: Surveillance Pattern Detection")
    print("-" * 70)

    # Simulate multiple correlated events
    for i in range(5):
        event = ThreatEvent(
            timestamp=datetime.now() + timedelta(minutes=i*10),
            event_type=f"Reconnaissance Activity {i+1}",
            severity=ThreatLevel.SUSPICIOUS,
            source_ip="203.0.113.42",  # Same source
            indicators=['time_correlation', 'multi_vector_attack'],
            confidence=0.7 + (i * 0.05)
        )
        system.analyze_threat(event)
        time.sleep(0.3)

    # Demo 4: Training Session
    print("\n[*] DEMO 4: Stress Inoculation Training")
    print("-" * 70)
    system.run_training_session()

    print("\n[+] Demo completed successfully!\n")


if __name__ == "__main__":
    demo_cia_system()
